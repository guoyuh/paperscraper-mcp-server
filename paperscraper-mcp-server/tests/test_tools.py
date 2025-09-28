#!/usr/bin/env python3
"""
Test script to verify individual tools work correctly.
"""

import sys
import os
import asyncio

# Add the current directory to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + "/..")

async def test_pubmed_search():
    """Test PubMed search tool."""
    try:
        print("Testing PubMed search...")

        # Import the tool
        from tools.pubmed_tools import search_pubmed_papers

        # Test with a simple query
        results = await search_pubmed_papers(
            keywords=["cancer", "treatment"],
            num_results=3
        )

        print(f"✓ PubMed search returned {len(results)} results")
        if results and not results[0].get("error"):
            print(f"  Sample result: {results[0].get('title', 'No title')[:100]}...")
        return True

    except Exception as e:
        print(f"✗ PubMed search error: {e}")
        return False

async def test_arxiv_search():
    """Test arXiv search tool."""
    try:
        print("Testing arXiv search...")

        # Import the tool
        from tools.arxiv_tools import search_arxiv_papers

        # Test with a simple query
        results = await search_arxiv_papers(
            keywords=["machine learning"],
            num_results=3
        )

        print(f"✓ arXiv search returned {len(results)} results")
        if results and not results[0].get("error"):
            print(f"  Sample result: {results[0].get('title', 'No title')[:100]}...")
        return True

    except Exception as e:
        print(f"✗ arXiv search error: {e}")
        return False

async def test_analysis_tools():
    """Test analysis tools."""
    try:
        print("Testing analysis tools...")

        # Import the tool
        from tools.analysis_tools import analyze_papers_batch

        # Test with sample data
        sample_papers = [
            {"title": "Paper 1", "abstract": "This is an abstract", "date": "2023-01-01"},
            {"title": "Paper 2", "abstract": "This is another abstract", "date": "2023-02-01"},
        ]

        results = await analyze_papers_batch(
            papers_data=sample_papers,
            analysis_type="basic"
        )

        print(f"✓ Analysis tool returned results: {results}")
        return True

    except Exception as e:
        print(f"✗ Analysis tool error: {e}")
        return False

async def main():
    """Run all tests."""
    print("Running tool tests...\n")

    tests = [
        test_analysis_tools,  # Run this first as it doesn't require network access
        test_pubmed_search,
        test_arxiv_search,
    ]

    passed = 0
    total = len(tests)

    for test in tests:
        try:
            if await test():
                passed += 1
        except Exception as e:
            print(f"✗ Test failed with exception: {e}")
        print()  # Add a blank line between tests

    print(f"Tests passed: {passed}/{total}")

    if passed == total:
        print("🎉 All tests passed!")
        return True
    else:
        print("❌ Some tests failed.")
        return False

if __name__ == "__main__":
    success = asyncio.run(main())
    sys.exit(0 if success else 1)