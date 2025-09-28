"""Preprint server search tools (bioRxiv, medRxiv, chemRxiv) for paperscraper MCP server"""

import asyncio
import logging
import os
import glob
from typing import List, Dict, Any, Optional
from mcp.server.fastmcp import FastMCP
from paperscraper.xrxiv.xrxiv_query import XRXivQuery
from paperscraper.get_dumps import biorxiv, medrxiv, chemrxiv
from utils.validators import validate_keywords
from utils.error_handlers import handle_exception

logger = logging.getLogger(__name__)

def get_latest_dump(server_name: str) -> Optional[str]:
    """
    Get the path to the latest dump file for a preprint server.

    Args:
        server_name: Name of the server ("biorxiv", "medrxiv", or "chemrxiv")

    Returns:
        Path to the latest dump file or None if not found
    """
    dump_root = "server_dumps"
    dump_paths = glob.glob(os.path.join(dump_root, f"{server_name}*"))

    if len(dump_paths) > 0:
        return sorted(dump_paths, reverse=True)[0]
    return None

async def search_biorxiv_papers(
    keywords: List[str],
    num_results: int = 10
) -> List[Dict[str, Any]]:
    """
    Search for papers on bioRxiv using keywords.

    Args:
        keywords: List of keywords to search for
        num_results: Number of results to return (default: 10)

    Returns:
        List of dictionaries containing paper metadata
    """
    logger.info(f"Searching bioRxiv for keywords: {keywords}")

    try:
        # Validate inputs
        validate_keywords(keywords)

        # Get the latest dump file
        dump_path = get_latest_dump("biorxiv")
        if not dump_path:
            return [{"error": "No bioRxiv dump file found. Please download dumps first."}]

        # Initialize the query object
        querier = XRXivQuery(dump_path)
        if querier.errored:
            return [{"error": "Failed to load bioRxiv dump file."}]

        # Format keywords for paperscraper
        # paperscraper expects a list of lists for AND/OR logic
        # We'll treat each keyword as AND-connected
        formatted_keywords = [[kw] for kw in keywords]

        # Perform search
        papers = querier.search_keywords(
            keywords=formatted_keywords,
            output_filepath=None
        )

        # Limit results to num_results
        papers = papers.head(num_results)

        # Convert DataFrame to list of dictionaries
        return papers.to_dict('records')

    except Exception as e:
        logger.error(f"Error searching bioRxiv: {str(e)}")
        return [{"error": f"An error occurred while searching bioRxiv: {str(e)}"}]

async def search_medrxiv_papers(
    keywords: List[str],
    num_results: int = 10
) -> List[Dict[str, Any]]:
    """
    Search for papers on medRxiv using keywords.

    Args:
        keywords: List of keywords to search for
        num_results: Number of results to return (default: 10)

    Returns:
        List of dictionaries containing paper metadata
    """
    logger.info(f"Searching medRxiv for keywords: {keywords}")

    try:
        # Validate inputs
        validate_keywords(keywords)

        # Get the latest dump file
        dump_path = get_latest_dump("medrxiv")
        if not dump_path:
            return [{"error": "No medRxiv dump file found. Please download dumps first."}]

        # Initialize the query object
        querier = XRXivQuery(dump_path)
        if querier.errored:
            return [{"error": "Failed to load medRxiv dump file."}]

        # Format keywords for paperscraper
        # paperscraper expects a list of lists for AND/OR logic
        # We'll treat each keyword as AND-connected
        formatted_keywords = [[kw] for kw in keywords]

        # Perform search
        papers = querier.search_keywords(
            keywords=formatted_keywords,
            output_filepath=None
        )

        # Limit results to num_results
        papers = papers.head(num_results)

        # Convert DataFrame to list of dictionaries
        return papers.to_dict('records')

    except Exception as e:
        logger.error(f"Error searching medRxiv: {str(e)}")
        return [{"error": f"An error occurred while searching medRxiv: {str(e)}"}]

async def search_chemrxiv_papers(
    keywords: List[str],
    num_results: int = 10
) -> List[Dict[str, Any]]:
    """
    Search for papers on chemRxiv using keywords.

    Args:
        keywords: List of keywords to search for
        num_results: Number of results to return (default: 10)

    Returns:
        List of dictionaries containing paper metadata
    """
    logger.info(f"Searching chemRxiv for keywords: {keywords}")

    try:
        # Validate inputs
        validate_keywords(keywords)

        # Get the latest dump file
        dump_path = get_latest_dump("chemrxiv")
        if not dump_path:
            return [{"error": "No chemRxiv dump file found. Please download dumps first."}]

        # Initialize the query object
        querier = XRXivQuery(dump_path)
        if querier.errored:
            return [{"error": "Failed to load chemRxiv dump file."}]

        # Format keywords for paperscraper
        # paperscraper expects a list of lists for AND/OR logic
        # We'll treat each keyword as AND-connected
        formatted_keywords = [[kw] for kw in keywords]

        # Perform search
        papers = querier.search_keywords(
            keywords=formatted_keywords,
            output_filepath=None
        )

        # Limit results to num_results
        papers = papers.head(num_results)

        # Convert DataFrame to list of dictionaries
        return papers.to_dict('records')

    except Exception as e:
        logger.error(f"Error searching chemRxiv: {str(e)}")
        return [{"error": f"An error occurred while searching chemRxiv: {str(e)}"}]

async def download_preprint_dumps() -> Dict[str, str]:
    """
    Download the latest dumps for all preprint servers.

    Returns:
        Dictionary with status for each server
    """
    logger.info("Downloading preprint server dumps")

    try:
        results = {}

        # Download bioRxiv dump
        try:
            await asyncio.to_thread(biorxiv)
            results["biorxiv"] = "Download successful"
        except Exception as e:
            results["biorxiv"] = f"Download failed: {str(e)}"

        # Download medRxiv dump
        try:
            await asyncio.to_thread(medrxiv)
            results["medrxiv"] = "Download successful"
        except Exception as e:
            results["medrxiv"] = f"Download failed: {str(e)}"

        # Download chemRxiv dump
        try:
            await asyncio.to_thread(chemrxiv)
            results["chemrxiv"] = "Download successful"
        except Exception as e:
            results["chemrxiv"] = f"Download failed: {str(e)}"

        return results

    except Exception as e:
        logger.error(f"Error downloading preprint dumps: {str(e)}")
        return {"error": f"An error occurred while downloading preprint dumps: {str(e)}"}

def register_tools(mcp: FastMCP):
    """Register tools with the given MCP instance."""
    mcp.tool()(search_biorxiv_papers)
    mcp.tool()(search_medrxiv_papers)
    mcp.tool()(search_chemrxiv_papers)
    mcp.tool()(download_preprint_dumps)