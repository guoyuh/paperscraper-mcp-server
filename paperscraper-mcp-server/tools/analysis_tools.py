"""Data analysis and plotting tools for paperscraper MCP server"""

import asyncio
import logging
from typing import List, Dict, Any, Optional
from mcp.server.fastmcp import FastMCP
import pandas as pd
# Updated imports to match current paperscraper library
from paperscraper.plotting import (
    plot_single,
    plot_comparison,
    plot_venn_two,
    plot_venn_three,
    plot_multiple_venn
)
from paperscraper.postprocessing import (
    aggregate_paper
)
from utils.error_handlers import handle_exception

logger = logging.getLogger(__name__)

async def analyze_papers_batch(
    papers_data: List[Dict[str, Any]],
    analysis_type: str = "basic"
) -> Dict[str, Any]:
    """
    Perform batch analysis on a collection of papers.

    Args:
        papers_data: List of paper metadata dictionaries
        analysis_type: Type of analysis to perform ("basic", "aggregate")

    Returns:
        Dictionary with analysis results
    """
    logger.info(f"Performing batch analysis on {len(papers_data)} papers")

    try:
        # Validate inputs
        if not isinstance(papers_data, list):
            return {"error": "Papers data must be a list"}

        if not papers_data:
            return {"error": "Papers data cannot be empty"}

        # Convert to DataFrame for processing
        df = pd.DataFrame(papers_data)

        results = {}

        if analysis_type == "basic":
            # Basic analysis - just return some statistics
            results["total_papers"] = len(papers_data)
            results["columns"] = list(df.columns)
            results["sample_data"] = papers_data[:3]  # First 3 papers as sample

        elif analysis_type == "aggregate":
            # Aggregate papers using paperscraper function
            aggregated = await asyncio.to_thread(
                aggregate_paper,
                papers=papers_data
            )
            results["aggregated_papers"] = aggregated

        else:
            results["error"] = f"Unknown analysis type: {analysis_type}"

        return results

    except Exception as e:
        logger.error(f"Error in batch analysis: {str(e)}")
        return {
            "error": f"An error occurred during batch analysis: {str(e)}"
        }

async def plot_comparison_chart(
    papers_data: List[Dict[str, Any]],
    column1: str,
    column2: str,
    output_path: str = "comparison.png"
) -> Dict[str, Any]:
    """
    Plot a comparison chart between two columns.

    Args:
        papers_data: List of paper metadata dictionaries
        column1: First column to compare
        column2: Second column to compare
        output_path: Path where the plot image should be saved

    Returns:
        Dictionary with plotting result
    """
    logger.info(f"Plotting comparison chart for {column1} vs {column2}")

    try:
        # Validate inputs
        if not isinstance(papers_data, list):
            return {"error": "Papers data must be a list"}

        if not papers_data:
            return {"error": "Papers data cannot be empty"}

        # Convert to DataFrame
        df = pd.DataFrame(papers_data)

        # Ensure columns exist
        if column1 not in df.columns:
            return {"error": f"Column '{column1}' not found in papers data"}

        if column2 not in df.columns:
            return {"error": f"Column '{column2}' not found in papers data"}

        # Plot comparison using asyncio.to_thread for I/O operations
        await asyncio.to_thread(
            plot_comparison,
            df=df,
            x=column1,
            y=column2,
            save_path=output_path
        )

        return {
            "success": True,
            "message": f"Comparison chart generated successfully at {output_path}",
            "output_path": output_path
        }

    except Exception as e:
        logger.error(f"Error plotting comparison chart: {str(e)}")
        return {
            "success": False,
            "error": f"An error occurred while plotting comparison chart: {str(e)}",
            "output_path": output_path
        }

def register_tools(mcp: FastMCP):
    """Register tools with the given MCP instance."""
    mcp.tool()(analyze_papers_batch)
    mcp.tool()(plot_comparison_chart)