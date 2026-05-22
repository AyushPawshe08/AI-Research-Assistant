import asyncio
import html
import time

import streamlit as st

from chains.research_pipeline import extract_urls, scrape_step, search_step, summarize_step


st.set_page_config(
    page_title="AI Research Assistant",
    page_icon="",
    layout="wide",
    initial_sidebar_state="collapsed",
)


st.markdown(
    """
    <style>
        :root {
            --bg: #fbfaf7;
            --surface: #ffffff;
            --text: #17201c;
            --muted: #68736f;
            --line: #dde5e1;
            --navy: #102a43;
            --navy-hover: #183b56;
            --teal: #1f7a6d;
            --amber: #b7791f;
            --shadow: 0 18px 45px rgba(16, 42, 67, 0.08);
        }

        .stApp {
            background:
                radial-gradient(circle at top left, rgba(31, 122, 109, 0.08), transparent 28rem),
                var(--bg);
            color: var(--text);
        }

        .main .block-container {
            max-width: 1120px;
            padding-top: 2rem;
            padding-bottom: 3rem;
        }

        h1, h2, h3, p, label, span {
            color: var(--text);
        }

        .hero {
            background: var(--surface);
            border: 1px solid var(--line);
            border-left: 5px solid var(--teal);
            border-radius: 8px;
            box-shadow: var(--shadow);
            padding: 1.45rem 1.55rem;
            margin-bottom: 1.3rem;
        }

        .hero .eyebrow {
            color: var(--teal);
            font-size: 0.78rem;
            font-weight: 800;
            letter-spacing: 0.08em;
            margin-bottom: 0.45rem;
            text-transform: uppercase;
        }

        .hero h1 {
            font-size: 2.25rem;
            line-height: 1.15;
            font-weight: 800;
            letter-spacing: 0;
            margin-bottom: 0.35rem;
        }

        .hero p {
            color: var(--muted);
            font-size: 1rem;
            margin: 0;
            max-width: 780px;
        }

        .metric-row {
            display: grid;
            grid-template-columns: repeat(3, minmax(0, 1fr));
            gap: 0.85rem;
            margin: 1.1rem 0 1.45rem;
        }

        .metric {
            border: 1px solid var(--line);
            border-radius: 8px;
            padding: 1rem;
            background: var(--surface);
            box-shadow: 0 10px 30px rgba(16, 42, 67, 0.05);
        }

        .metric .label {
            color: var(--muted);
            font-size: 0.8rem;
            margin-bottom: 0.25rem;
        }

        .metric .value {
            color: var(--navy);
            font-size: 1.25rem;
            font-weight: 750;
        }

        .section-title {
            color: var(--navy);
            font-size: 1.05rem;
            font-weight: 800;
            margin: 1.2rem 0 0.55rem;
        }

        .answer-shell {
            border: 1px solid var(--line);
            border-top: 4px solid var(--navy);
            border-radius: 8px;
            background: var(--surface);
            box-shadow: var(--shadow);
            padding: 0.3rem 1rem 0.45rem;
            margin-bottom: 1.15rem;
        }

        .source-item {
            border: 1px solid var(--line);
            border-left: 4px solid var(--teal);
            border-radius: 8px;
            padding: 0.9rem 1rem;
            margin-bottom: 0.6rem;
            background: var(--surface);
        }

        .source-item a {
            color: var(--navy);
            text-decoration: none;
            font-weight: 650;
            overflow-wrap: anywhere;
        }

        .source-item a:hover {
            color: var(--teal);
            text-decoration: underline;
        }

        .source-item p {
            color: var(--muted);
            font-size: 0.88rem;
            margin: 0.35rem 0 0;
        }

        .stTextArea textarea {
            color: var(--text) !important;
            border-radius: 8px;
            border-color: var(--line);
            background: var(--surface);
            font-size: 1rem;
            box-shadow: 0 10px 30px rgba(16, 42, 67, 0.04);
            caret-color: var(--text);
        }

        .stTextArea textarea::placeholder {
            color: var(--muted);
            opacity: 1;
        }

        .stTextArea textarea:focus {
            border-color: var(--teal);
            box-shadow: 0 0 0 1px var(--teal);
        }

        .stButton button {
            border-radius: 8px;
            background: var(--navy);
            color: #ffffff !important;
            border: 1px solid var(--navy);
            font-weight: 700;
            min-height: 2.85rem;
        }

        .stButton button:hover {
            background: var(--navy-hover);
            color: #ffffff !important;
            border-color: var(--navy-hover);
        }

        .stButton button:focus,
        .stButton button:active {
            color: #ffffff !important;
        }

        .stButton button p,
        .stButton button span,
        .stButton button div {
            color: #ffffff !important;
        }

        div[data-testid="stSidebar"] {
            background: #f6f3ec;
            border-right: 1px solid var(--line);
        }

        div[data-testid="stStatus"] {
            border: 1px solid var(--line);
            border-radius: 8px;
            background: var(--surface);
        }

        .stAlert {
            border-radius: 8px;
        }

        @media (max-width: 760px) {
            .metric-row {
                grid-template-columns: 1fr;
            }

            .hero h1 {
                font-size: 1.7rem;
            }
        }
    </style>
    """,
    unsafe_allow_html=True,
)


async def run_research(query: str, progress):
    started_at = time.perf_counter()

    progress.update(label="Searching the web with Tavily...", state="running")
    search_results = search_step(query)
    urls = extract_urls(search_results)

    progress.update(label="Reading the most relevant pages...", state="running")
    scraped_data = await scrape_step(urls)

    progress.update(label="Synthesizing findings with the research model...", state="running")
    answer = summarize_step(scraped_data)

    elapsed = time.perf_counter() - started_at
    return {
        "answer": answer,
        "urls": urls[:3],
        "scraped_data": scraped_data,
        "elapsed": elapsed,
    }


def run_async(coro):
    try:
        return asyncio.run(coro)
    except RuntimeError:
        loop = asyncio.new_event_loop()
        try:
            return loop.run_until_complete(coro)
        finally:
            loop.close()


if "history" not in st.session_state:
    st.session_state.history = []


st.markdown(
    """
    <div class="hero">
        <div class="eyebrow">Research workspace</div>
        <h1>AI Research Assistant</h1>
        <p>Ask a research question, search the web, read source pages, and get a concise source-backed summary.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

with st.sidebar:
    st.subheader("Research Settings")
    st.caption("The current backend reads the top 3 URLs from Tavily and summarizes scraped content.")
    st.divider()
    st.caption("Tip: specific questions produce faster and cleaner summaries.")


query = st.text_area(
    "Research question",
    placeholder="Example: What are the latest trends in AI agents for software engineering?",
    height=110,
)

left, right = st.columns([1, 3])
with left:
    submitted = st.button("Run Research", use_container_width=True)
with right:
    st.caption("Results usually take longer when sources are slow or the model is large.")


if submitted:
    clean_query = query.strip()

    if not clean_query:
        st.warning("Enter a research question first.")
    else:
        try:
            with st.status("Preparing research workflow...", expanded=True) as status:
                result = run_async(run_research(clean_query, status))
                status.update(label="Research complete.", state="complete", expanded=False)

            st.session_state.history.insert(
                0,
                {
                    "query": clean_query,
                    **result,
                },
            )

        except Exception as exc:
            st.error(f"Research failed: {exc}")


if st.session_state.history:
    latest = st.session_state.history[0]

    st.markdown(
        f"""
        <div class="metric-row">
            <div class="metric">
                <div class="label">Sources selected</div>
                <div class="value">{len(latest["urls"])}</div>
            </div>
            <div class="metric">
                <div class="label">Pages processed</div>
                <div class="value">{len(latest["scraped_data"])}</div>
            </div>
            <div class="metric">
                <div class="label">Response time</div>
                <div class="value">{latest["elapsed"]:.1f}s</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown('<div class="section-title">Answer</div>', unsafe_allow_html=True)
    st.markdown('<div class="answer-shell">', unsafe_allow_html=True)
    st.markdown(latest["answer"])
    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown('<div class="section-title">Sources</div>', unsafe_allow_html=True)
    for index, url in enumerate(latest["urls"], start=1):
        scraped = latest["scraped_data"][index - 1] if index <= len(latest["scraped_data"]) else {}
        preview = scraped.get("content", "")[:220] if isinstance(scraped, dict) else ""
        safe_url = html.escape(url, quote=True)
        safe_preview = html.escape(preview)

        st.markdown(
            f"""
            <div class="source-item">
                <a href="{safe_url}" target="_blank" rel="noopener noreferrer">{index}. {safe_url}</a>
                <p>{safe_preview}{"..." if len(preview) == 220 else ""}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    if len(st.session_state.history) > 1:
        with st.expander("Previous research"):
            for item in st.session_state.history[1:5]:
                st.markdown(f"**{item['query']}**")
                st.caption(f"{len(item['urls'])} sources | {item['elapsed']:.1f}s")
