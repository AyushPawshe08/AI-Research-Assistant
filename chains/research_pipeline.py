from langchain_core.runnables import RunnableLambda
import asyncio

from tools.tavily_tool import tavily_search
from tools.scrapper_tool import async_scrape_website

from config.settings import llm

def search_step(query: str):

    search_results = tavily_search(query)

    return search_results


def extract_urls(search_results):

    urls = []

    results = search_results.get("results", [])

    for item in results:

        url = item.get("url")

        if url:
            urls.append(url)

    return urls


async def scrape_step(urls):

    tasks = []

    for url in urls[:3]:

        tasks.append(
            async_scrape_website(url)
        )

    results = await asyncio.gather(*tasks)

    return results


def summarize_step(scraped_data):

    combined_content = ""

    for item in scraped_data:

        combined_content += f"""

        URL: {item['url']}

        CONTENT:
        {item['content']}

        """
    
    prompt = f"""
    You are an expert research analyst.

    Analyze and summarize the following research data:

    {combined_content}

    Provide:
    1. Key findings
    2. Important trends
    3. Final conclusion
    """

    response = llm.invoke(prompt)

    return response.content

pipeline = (
    RunnableLambda(search_step)
    | RunnableLambda(extract_urls)
    | RunnableLambda(scrape_step)
    | RunnableLambda(summarize_step)
)
