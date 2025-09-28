"""Journal impact factor tools for paperscraper MCP server"""

import asyncio
import logging
from typing import Dict, Any, List
from mcp.server.fastmcp import FastMCP
from paperscraper.impact import Impactor
from utils.error_handlers import handle_exception

logger = logging.getLogger(__name__)

async def get_journal_impact_factor(
    journal_name: str,
    year: int = 2023
) -> Dict[str, Any]:
    """
    Get the impact factor for a journal.

    Args:
        journal_name: Name of the journal
        year: Year for which to get the impact factor (default: 2023)

    Returns:
        Dictionary with impact factor information
    """
    logger.info(f"Getting impact factor for journal: {journal_name}")

    try:
        # Validate inputs
        if not isinstance(journal_name, str) or not journal_name.strip():
            return {"error": "Journal name must be a non-empty string"}

        if not isinstance(year, int) or year < 1900 or year > 2030:
            return {"error": "Year must be a valid integer between 1900 and 2030"}

        # Initialize the impact factor retriever
        impactor = Impactor()

        # Get impact factor using asyncio.to_thread for I/O operations
        impact_factor = await asyncio.to_thread(
            impactor.get,
            journal_name=journal_name,
            year=year
        )

        return {
            "journal": journal_name,
            "year": year,
            "impact_factor": impact_factor
        }

    except Exception as e:
        logger.error(f"Error getting impact factor for journal '{journal_name}': {str(e)}")
        return {
            "journal": journal_name,
            "year": year,
            "error": f"An error occurred while getting impact factor: {str(e)}"
        }

async def get_multiple_journal_impact_factors(
    journal_names: List[str],
    year: int = 2023
) -> List[Dict[str, Any]]:
    """
    Get the impact factors for multiple journals.

    Args:
        journal_names: List of journal names
        year: Year for which to get the impact factors (default: 2023)

    Returns:
        List of dictionaries with impact factor information for each journal
    """
    logger.info(f"Getting impact factors for {len(journal_names)} journals")

    try:
        # Validate inputs
        if not isinstance(journal_names, list):
            return [{"error": "Journal names must be a list"}]

        if not isinstance(year, int) or year < 1900 or year > 2030:
            return [{"error": "Year must be a valid integer between 1900 and 2030"}]

        results = []

        # Initialize the impact factor retriever
        impactor = Impactor()

        # Get impact factors for each journal
        for journal_name in journal_names:
            try:
                if not isinstance(journal_name, str) or not journal_name.strip():
                    results.append({
                        "journal": journal_name,
                        "year": year,
                        "error": "Journal name must be a non-empty string"
                    })
                    continue

                # Get impact factor using asyncio.to_thread for I/O operations
                impact_factor = await asyncio.to_thread(
                    impactor.get,
                    journal_name=journal_name,
                    year=year
                )

                results.append({
                    "journal": journal_name,
                    "year": year,
                    "impact_factor": impact_factor
                })

            except Exception as e:
                logger.error(f"Error getting impact factor for journal '{journal_name}': {str(e)}")
                results.append({
                    "journal": journal_name,
                    "year": year,
                    "error": f"An error occurred while getting impact factor: {str(e)}"
                })

        return results

    except Exception as e:
        logger.error(f"Error getting impact factors for multiple journals: {str(e)}")
        return [{
            "error": f"An error occurred while getting impact factors: {str(e)}"
        }]

def register_tools(mcp: FastMCP):
    """Register tools with the given MCP instance."""
    mcp.tool()(get_journal_impact_factor)
    mcp.tool()(get_multiple_journal_impact_factors)