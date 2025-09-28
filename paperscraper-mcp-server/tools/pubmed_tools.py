"""PubMed search tools for paperscraper MCP server"""

import asyncio
import logging
from typing import List, Dict, Any, Union, Optional
from mcp.server.fastmcp import FastMCP
from paperscraper.pubmed import get_and_dump_pubmed_papers, get_pubmed_papers
from utils.validators import validate_keywords, validate_date_format
from utils.error_handlers import handle_exception

logger = logging.getLogger(__name__)

# Tool functions (without decorators)
async def search_pubmed_papers(
    keywords: List[str],
    num_results: int = 10,
    start_date: Optional[str] = None,
    end_date: Optional[str] = None
) -> List[Dict[str, Any]]:
    """
    Search for papers on PubMed using keywords.

    Args:
        keywords: List of keywords to search for
        num_results: Number of results to return (default: 10)
        start_date: Start date for search in YYYY/MM/DD format (optional)
        end_date: End date for search in YYYY/MM/DD format (optional)

    Returns:
        List of dictionaries containing paper metadata
    """
    logger.info(f"Searching PubMed for keywords: {keywords}")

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
        if start_date and start_date != "None":
            query += f" AND ({start_date}[Date - Publication] : "
            if end_date and end_date != "None":
                query += f"{end_date}[Date - Publication])"
            else:
                query += "3000[Date - Publication])"
        elif end_date and end_date != "None":
            query += f" AND (1900[Date - Publication] : {end_date}[Date - Publication])"

        # Perform search using asyncio.to_thread for I/O operations
        papers = await asyncio.to_thread(
            get_pubmed_papers,
            query=query,
            max_results=num_results
        )

        # Convert DataFrame to list of dictionaries
        return papers.to_dict('records')

    except Exception as e:
        logger.error(f"Error searching PubMed: {str(e)}")
        return [{"error": f"An error occurred while searching PubMed: {str(e)}"}]

async def search_pubmed_advanced(
    query: str,
    num_results: int = 10
) -> List[Dict[str, Any]]:
    """
    Perform an advanced search on PubMed using a custom query.

    Args:
        query: PubMed search query string
        num_results: Number of results to return (default: 10)

    Returns:
        List of dictionaries containing paper metadata
    """
    logger.info(f"Performing advanced PubMed search with query: {query}")

    try:
        # Perform search using asyncio.to_thread for I/O operations
        papers = await asyncio.to_thread(
            get_pubmed_papers,
            query=query,
            max_results=num_results
        )

        # Convert DataFrame to list of dictionaries
        return papers.to_dict('records')

    except Exception as e:
        logger.error(f"Error in advanced PubMed search: {str(e)}")
        return [{"error": f"An error occurred during advanced PubMed search: {str(e)}"}]

def register_tools(mcp: FastMCP):
    """Register tools with the given MCP instance."""
    mcp.tool()(search_pubmed_papers)
    mcp.tool()(search_pubmed_advanced)