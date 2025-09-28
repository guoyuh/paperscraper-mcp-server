"""arXiv search tools for paperscraper MCP server"""

import asyncio
import logging
from typing import List, Dict, Any, Optional
from mcp.server.fastmcp import FastMCP
from paperscraper.arxiv import get_and_dump_arxiv_papers, get_arxiv_papers_api
from utils.validators import validate_keywords, validate_date_format
from utils.error_handlers import handle_exception

logger = logging.getLogger(__name__)

async def search_arxiv_papers(
    keywords: List[str],
    num_results: int = 10,
    start_date: Optional[str] = None,
    end_date: Optional[str] = None,
    backend: str = "api"
) -> List[Dict[str, Any]]:
    """
    Search for papers on arXiv using keywords.

    Args:
        keywords: List of keywords to search for
        num_results: Number of results to return (default: 10)
        start_date: Start date for search in YYYY/MM/DD format (optional)
        end_date: End date for search in YYYY/MM/DD format (optional)
        backend: Backend to use ("api" or "local")

    Returns:
        List of dictionaries containing paper metadata
    """
    logger.info(f"Searching arXiv for keywords: {keywords}")

    try:
        # Validate inputs
        validate_keywords(keywords)
        if start_date:
            validate_date_format(start_date)
        if end_date:
            validate_date_format(end_date)

        # Format query for paperscraper
        # Join keywords with AND operator
        query = " AND ".join(keywords)

        # Perform search using asyncio.to_thread for I/O operations
        papers = await asyncio.to_thread(
            get_arxiv_papers_api,
            query=query,
            max_results=num_results,
            client_options={"num_retries": 3}  # Reduce retries for faster response
        )

        # Convert DataFrame to list of dictionaries
        return papers.to_dict('records')

    except Exception as e:
        logger.error(f"Error searching arXiv: {str(e)}")
        return [{"error": f"An error occurred while searching arXiv: {str(e)}"}]

async def search_arxiv_advanced(
    query: str,
    num_results: int = 10,
    backend: str = "api"
) -> List[Dict[str, Any]]:
    """
    Perform an advanced search on arXiv using a custom query.

    Args:
        query: arXiv search query string
        num_results: Number of results to return (default: 10)
        backend: Backend to use ("api" or "local")

    Returns:
        List of dictionaries containing paper metadata
    """
    logger.info(f"Performing advanced arXiv search with query: {query}")

    try:
        # Perform search using asyncio.to_thread for I/O operations
        papers = await asyncio.to_thread(
            get_arxiv_papers_api,
            query=query,
            max_results=num_results,
            client_options={"num_retries": 3}  # Reduce retries for faster response
        )

        # Convert DataFrame to list of dictionaries
        return papers.to_dict('records')

    except Exception as e:
        logger.error(f"Error in advanced arXiv search: {str(e)}")
        return [{"error": f"An error occurred during advanced arXiv search: {str(e)}"}]

def register_tools(mcp: FastMCP):
    """Register tools with the given MCP instance."""
    mcp.tool()(search_arxiv_papers)
    mcp.tool()(search_arxiv_advanced)