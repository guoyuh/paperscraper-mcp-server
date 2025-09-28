"""Test file for content extraction tools"""

import asyncio
import sys
import os

# Add the current directory to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from tools.content_extraction_tools import extract_pdf_content, download_and_extract_paper, download_xml_paper

async def test_extract_pdf_content():
    """Test PDF content extraction tool"""
    print("Testing PDF content extraction...")

    # Test with a sample PDF file (if exists)
    if os.path.exists("sample.pdf"):
        result = await extract_pdf_content("sample.pdf", max_pages=2)
        print(f"PDF extraction result: {result}")
    else:
        print("Sample PDF file not found. Skipping test.")

async def test_download_and_extract_paper():
    """Test download and extract paper tool"""
    print("Testing download and extract paper...")

    # Test with a sample paper (you would need to provide actual paper metadata)
    paper_metadata = {
        "doi": "10.1038/s41586-020-2649-2"  # Example DOI
    }

    result = await download_and_extract_paper(
        paper_metadata=paper_metadata,
        filepath="test_paper",
        save_metadata=False,
        max_pages=3
    )
    print(f"Download and extract result: {result}")

async def test_download_xml_paper():
    """Test XML paper download tool"""
    print("Testing XML paper download...")

    # Test with a sample paper (you would need to provide actual paper metadata)
    paper_metadata = {
        "doi": "10.1038/s41586-020-2649-2"  # Example DOI
    }

    result = await download_xml_paper(
        paper_metadata=paper_metadata,
        filepath="test_xml_paper"
    )
    print(f"XML download result: {result}")

async def main():
    """Run all tests"""
    print("Running content extraction tools tests...")

    await test_extract_pdf_content()
    await test_download_and_extract_paper()
    await test_download_xml_paper()

    print("All tests completed.")

if __name__ == "__main__":
    asyncio.run(main())