import json

from langchain_core.tools import tool
from tools.tavily_tool import tavily_search
from tools.scrapper_tool import scrape_website


@tool
def search_web(query: str) -> str:
    """Search the web for current information using Tavily Search."""
    return json.dumps(tavily_search(query), ensure_ascii=False)


@tool
def scrape_url(url: str) -> str:
    """Scrape and return the text content of a website given its URL."""
    return scrape_website(url)


# A single list that agents can consume directly
all_tools = [search_web, scrape_url]
