from crewai.tools import tool
from langchain_community.tools import DuckDuckGoSearchRun

_search = DuckDuckGoSearchRun()


@tool("Web Search")
def web_search(query: str) -> str:
    """Search the web for up-to-date information."""
    return _search.run(query)
