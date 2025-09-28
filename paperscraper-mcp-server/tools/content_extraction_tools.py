"""Content extraction tools for paperscraper MCP server"""

import asyncio
import logging
import os
import PyPDF2
from typing import Dict, Any, Optional
from mcp.server.fastmcp import FastMCP
from paperscraper.pdf.pdf import save_pdf
from utils.validators import validate_doi
from utils.error_handlers import handle_exception

logger = logging.getLogger(__name__)

async def extract_pdf_content(
    filepath: str,
    max_pages: Optional[int] = None
) -> Dict[str, Any]:
    """
    Extract text content from a PDF file.

    Args:
        filepath: Path to the PDF file
        max_pages: Maximum number of pages to extract (None for all pages)

    Returns:
        Dictionary with extraction result information
    """
    logger.info(f"Extracting content from PDF: {filepath}")

    try:
        # Check if file exists
        if not os.path.exists(filepath):
            return {
                "success": False,
                "error": f"PDF file not found: {filepath}"
            }

        # Extract text content from PDF
        with open(filepath, 'rb') as pdf_file:
            pdf_reader = PyPDF2.PdfReader(pdf_file)
            total_pages = len(pdf_reader.pages)

            # Determine how many pages to extract
            pages_to_extract = min(max_pages, total_pages) if max_pages else total_pages

            # Extract text from pages
            text = ''
            for i in range(pages_to_extract):
                page = pdf_reader.pages[i]
                text += page.extract_text()

        return {
            "success": True,
            "message": f"Successfully extracted content from {pages_to_extract}/{total_pages} pages",
            "total_pages": total_pages,
            "extracted_pages": pages_to_extract,
            "content": text[:10000],  # Limit content size for response
            "content_length": len(text)
        }

    except Exception as e:
        logger.error(f"Error extracting PDF content: {str(e)}")
        return {
            "success": False,
            "error": f"An error occurred while extracting PDF content: {str(e)}"
        }

async def download_and_extract_paper(
    paper_metadata: Dict[str, Any],
    filepath: str,
    save_metadata: bool = False,
    max_pages: Optional[int] = None
) -> Dict[str, Any]:
    """
    Download a paper PDF and extract its content.

    Args:
        paper_metadata: Dictionary containing paper metadata with 'doi' key
        filepath: Path where the PDF should be saved
        save_metadata: Whether to save paper metadata as a separate JSON file
        max_pages: Maximum number of pages to extract (None for all pages)

    Returns:
        Dictionary with download and extraction result information
    """
    logger.info(f"Downloading and extracting paper with DOI: {paper_metadata.get('doi', 'unknown')}")

    try:
        # First download the PDF
        download_result = await asyncio.to_thread(
            save_pdf,
            paper_metadata=paper_metadata,
            filepath=filepath,
            save_metadata=save_metadata
        )

        # Check if download was successful
        if not os.path.exists(filepath + ".pdf"):
            # Try with .pdf extension
            pdf_filepath = filepath if filepath.endswith(".pdf") else filepath + ".pdf"
            if not os.path.exists(pdf_filepath):
                return {
                    "success": False,
                    "error": "Failed to download PDF file"
                }
        else:
            pdf_filepath = filepath + ".pdf"

        # Extract content from the downloaded PDF
        extraction_result = await extract_pdf_content(pdf_filepath, max_pages)

        return {
            "success": True,
            "message": f"Paper downloaded and content extracted successfully",
            "download_result": {
                "filepath": pdf_filepath
            },
            "extraction_result": extraction_result
        }

    except Exception as e:
        logger.error(f"Error downloading and extracting paper: {str(e)}")
        return {
            "success": False,
            "error": f"An error occurred while downloading and extracting the paper: {str(e)}"
        }

async def download_xml_paper(
    paper_metadata: Dict[str, Any],
    filepath: str
) -> Dict[str, Any]:
    """
    Download a paper XML file using its metadata.

    Args:
        paper_metadata: Dictionary containing paper metadata with 'doi' key
        filepath: Path where the XML should be saved (without extension)

    Returns:
        Dictionary with download result information
    """
    logger.info(f"Downloading XML for paper with DOI: {paper_metadata.get('doi', 'unknown')}")

    try:
        # Validate inputs
        if "doi" not in paper_metadata:
            return {"error": "Paper metadata must contain 'doi' key"}

        validate_doi(paper_metadata["doi"])

        # Handle relative paths by converting to absolute paths
        if not os.path.isabs(filepath):
            filepath = os.path.abspath(filepath)

        # Ensure the directory exists
        directory = os.path.dirname(filepath)
        if directory:
            os.makedirs(directory, exist_ok=True)

        # For XML download, we'll use the same save_pdf function which will attempt
        # to download XML through fallback mechanisms
        await asyncio.to_thread(
            save_pdf,
            paper_metadata=paper_metadata,
            filepath=filepath
        )

        # Check if XML file was downloaded (fallback mechanisms)
        xml_filepath = filepath + ".xml"
        if os.path.exists(xml_filepath):
            # Read the XML content
            with open(xml_filepath, 'r', encoding='utf-8') as xml_file:
                content = xml_file.read()

            return {
                "success": True,
                "message": f"XML downloaded successfully to {xml_filepath}",
                "filepath": xml_filepath,
                "content": content[:10000],  # Limit content size for response
                "content_length": len(content)
            }
        else:
            return {
                "success": False,
                "error": "XML file not available for this paper. Only PDF version could be downloaded.",
                "pdf_filepath": filepath + ".pdf" if os.path.exists(filepath + ".pdf") else None
            }

    except Exception as e:
        logger.error(f"Error downloading XML: {str(e)}")
        return {
            "success": False,
            "error": f"An error occurred while downloading the XML: {str(e)}"
        }

def register_tools(mcp: FastMCP):
    """Register tools with the given MCP instance."""
    mcp.tool()(extract_pdf_content)
    mcp.tool()(download_and_extract_paper)
    mcp.tool()(download_xml_paper)