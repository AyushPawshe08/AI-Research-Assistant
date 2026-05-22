from tavily import TavilyClient
from config.settings import TAVILY_API_KEY

tavily_client = TavilyClient(api_key=TAVILY_API_KEY)

def tavily_search(query : str , max_results : int = 5):
    """
    Performing web search using Tavily API
    """

    response = tavily_client.search(
        query=query,
        search_depth='advanced',
        max_results=max_results
    )

    return response
