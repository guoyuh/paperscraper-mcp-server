"""Citation retrieval tools for paperscraper MCP server"""

import asyncio
import logging
from typing import Dict, Any, Union
from mcp.server.fastmcp import FastMCP
from paperscraper.citations.citations import get_citations_by_doi, get_citations_from_title
from utils.validators import validate_doi
from utils.error_handlers import handle_exception

logger = logging.getLogger(__name__)

async def get_paper_citations_by_doi(
    doi: str
) -> Dict[str, Any]:
    """
    Get the number of citations for a paper using its DOI.

    Args:
        doi: DOI of the paper

    Returns:
        Dictionary with citation count
    """
    logger.info(f"Getting citations for paper with DOI: {doi}")

    try:
        # Validate inputs
        validate_doi(doi)

        # Get citations using asyncio.to_thread for I/O operations
        citations = await asyncio.to_thread(
            get_citations_by_doi,
            doi=doi
        )

        return {
            "doi": doi,
            "citations": citations
        }

    except Exception as e:
        logger.error(f"Error getting citations for DOI {doi}: {str(e)}")
        return {
            "doi": doi,
            "error": f"An error occurred while getting citations: {str(e)}"
        }

async def get_paper_citations_by_title(
    title: str
) -> Dict[str, Any]:
    """
    Get the number of citations for a paper using its title.

    Args:
        title: Title of the paper

    Returns:
        Dictionary with citation count
    """
    logger.info(f"Getting citations for paper with title: {title}")

    try:
        # Validate inputs
        if not isinstance(title, str) or not title.strip():
            return {"error": "Title must be a non-empty string"}

        # Get citations using asyncio.to_thread for I/O operations
        citations = await asyncio.to_thread(
            get_citations_from_title,
            title=title
        )

        return {
            "title": title,
            "citations": citations
        }

    except Exception as e:
        logger.error(f"Error getting citations for title '{title}': {str(e)}")
        return {
            "title": title,
            "error": f"An error occurred while getting citations: {str(e)}"
        }

def register_tools(mcp: FastMCP):
    """Register tools with the given MCP instance."""
    mcp.tool()(get_paper_citations_by_doi)
    mcp.tool()(get_paper_citations_by_title)