from langchain.agents import create_agent

from tools.langchain_tools import all_tools
from config.settings import llm


def build_agent():

    agent = create_agent(
        model=llm,
        tools=all_tools,
        system_prompt="""
You are an advanced AI research assistant.

You have access to the following tools:
1. Tavily Search → for finding latest information from the internet
2. Web Scraper → for extracting webpage content

RULES:
- Always use Tavily Search first for research questions.
- If search results contain useful URLs, use Web Scraper to extract deeper information.
- Never make up information.
- Use tools whenever external information is needed.
- Think step-by-step before answering.

Your goal is to provide accurate and research-backed responses.
"""
    )

    return agent