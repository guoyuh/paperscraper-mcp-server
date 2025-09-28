#!/usr/bin/env python3
"""Test fixed MCP download_paper_pdf tool"""

import asyncio
import os
import sys

# Add the current directory to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from tools.pdf_tools import download_paper_pdf

async def test_fixed_mcp_download():
    """Test the fixed MCP download_paper_pdf function"""

    # Test paper metadata
    paper_metadata = {
        "doi": "10.1038/s41586-020-2649-2",
        "title": "Array programming with NumPy",
        "authors": ["Harris, Charles R.", "Millman, K. Jarrod"],
        "journal": "Nature",
        "date": "2020-09-01"
    }

    # Test with relative path
    filepath = "fixed_test_paper.pdf"

    print(f"Testing FIXED MCP download_paper_pdf of paper with DOI: {paper_metadata['doi']}")
    print(f"Saving to relative path: {filepath}")
    print(f"Absolute path will be: {os.path.abspath(filepath)}")

    try:
        result = await download_paper_pdf(
            paper_metadata=paper_metadata,
            filepath=filepath,
            save_metadata=True
        )

        print("MCP Download result:")
        print(result)

        # Check if file was actually created
        if os.path.exists(filepath):
            file_size = os.path.getsize(filepath)
            print(f"PDF file created successfully. Size: {file_size} bytes")
        else:
            print("PDF file was not created.")

    except Exception as e:
        print(f"Error during MCP download: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(test_fixed_mcp_download())