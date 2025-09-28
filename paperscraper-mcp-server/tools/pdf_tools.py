"""PDF download tools for paperscraper MCP server - Fixed version"""

import asyncio
import logging
import os
from pathlib import Path
from typing import Dict, Any, Optional
from mcp.server.fastmcp import FastMCP
from paperscraper.pdf.pdf import save_pdf
from utils.validators import validate_doi
from utils.error_handlers import handle_exception

logger = logging.getLogger(__name__)

async def download_paper_pdf(
    paper_metadata: Dict[str, Any],
    filepath: str,
    save_metadata: bool = False
) -> Dict[str, Any]:
    """
    Download a paper PDF using its metadata.

    Args:
        paper_metadata: Dictionary containing paper metadata with 'doi' key
        filepath: Path where the PDF should be saved
        save_metadata: Whether to save paper metadata as a separate JSON file

    Returns:
        Dictionary with download result information
    """
    logger.info(f"Downloading PDF for paper with DOI: {paper_metadata.get('doi', 'unknown')}")

    try:
        # Validate inputs
        if "doi" not in paper_metadata:
            return {"error": "Paper metadata must contain 'doi' key"}

        validate_doi(paper_metadata["doi"])

        # Handle relative paths by converting to absolute paths
        if not os.path.isabs(filepath):
            # Use current working directory for relative paths
            filepath = os.path.abspath(filepath)

        # Ensure the directory exists
        directory = os.path.dirname(filepath)
        if directory:  # Only create directory if it's not empty
            os.makedirs(directory, exist_ok=True)
        else:
            # If directory is empty (file in current directory), ensure current directory exists
            os.makedirs(os.getcwd(), exist_ok=True)

        # Download PDF using asyncio.to_thread for I/O operations
        await asyncio.to_thread(
            save_pdf,
            paper_metadata=paper_metadata,
            filepath=filepath,
            save_metadata=save_metadata
        )

        return {
            "success": True,
            "message": f"PDF downloaded successfully to {filepath}",
            "filepath": filepath
        }

    except Exception as e:
        logger.error(f"Error downloading PDF: {str(e)}")
        return {
            "success": False,
            "error": f"An error occurred while downloading the PDF: {str(e)}",
            "filepath": filepath
        }

async def download_papers_batch(
    dump_path: str,
    pdf_path: str,
    key_to_save: str = "doi",
    save_metadata: bool = False
) -> Dict[str, Any]:
    """
    Download PDFs for multiple papers from a dump file.

    Args:
        dump_path: Path to a .jsonl file with paper metadata
        pdf_path: Path to a folder where the files will be stored
        key_to_save: Key in the paper metadata to use as filename ('doi' or 'title')
        save_metadata: Whether to save paper metadata as separate JSON files

    Returns:
        Dictionary with batch download result information
    """
    logger.info(f"Downloading PDFs batch from {dump_path} to {pdf_path}")

    try:
        from paperscraper.pdf.pdf import save_pdf_from_dump

        # Handle relative paths by converting to absolute paths
        if not os.path.isabs(pdf_path):
            pdf_path = os.path.abspath(pdf_path)

        if not os.path.isabs(dump_path):
            dump_path = os.path.abspath(dump_path)

        # Ensure the directory exists
        os.makedirs(pdf_path, exist_ok=True)

        # Download PDFs using asyncio.to_thread for I/O operations
        await asyncio.to_thread(
            save_pdf_from_dump,
            dump_path=dump_path,
            pdf_path=pdf_path,
            key_to_save=key_to_save,
            save_metadata=save_metadata
        )

        return {
            "success": True,
            "message": f"Batch PDF download completed to {pdf_path}",
            "pdf_path": pdf_path
        }

    except Exception as e:
        logger.error(f"Error in batch PDF download: {str(e)}")
        return {
            "success": False,
            "error": f"An error occurred during batch PDF download: {str(e)}",
            "pdf_path": pdf_path
        }

def register_tools(mcp: FastMCP):
    """Register tools with the given MCP instance."""
    mcp.tool()(download_paper_pdf)
    mcp.tool()(download_papers_batch)