import logging
from duckduckgo_search import DDGS
from app.tools import BaseTool, register_tool

logger = logging.getLogger(__name__)

@register_tool
class WebSearchTool(BaseTool):
    name = "web_search"
    description = "Searches the web for information using DuckDuckGo. Returns a summary of the top search results."
    parameters = {
        "type": "object",
        "properties": {
            "query": {
                "type": "string",
                "description": "The search query (e.g., 'latest news about artificial intelligence')"
            },
            "max_results": {
                "type": "integer",
                "description": "The maximum number of results to return (default: 5)"
            }
        },
        "required": ["query"]
    }

    def execute(self, query: str, max_results: int = 5) -> str:
        logger.info(f"Executing web_search with query: '{query}', max_results: {max_results}")
        try:
            with DDGS() as ddgs:
                results = list(ddgs.text(query, max_results=max_results))
            
            if not results:
                return "No results found."

            formatted_results = []
            for i, res in enumerate(results):
                formatted_results.append(f"{i+1}. {res.get('title', 'No title')}\nURL: {res.get('href', 'No URL')}\nSnippet: {res.get('body', 'No snippet')}\n")
            
            return "\n".join(formatted_results)
        except Exception as e:
            logger.error(f"Web search failed: {e}")
            return f"Error executing web search: {str(e)}"
