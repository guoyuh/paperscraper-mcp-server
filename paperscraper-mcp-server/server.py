from typing import Any, List, Dict, Optional, Union
import asyncio
import logging
from mcp.server.fastmcp import FastMCP
from config.logging_config import setup_logging

# Set up logging
setup_logging()
logger = logging.getLogger(__name__)

# Initialize FastMCP server
mcp = FastMCP("paperscraper")

# Import all tool modules to register their tools
try:
    from tools.pubmed_tools import *
    from tools.arxiv_tools import *
    from tools.xrxiv_tools import *
    from tools.pdf_tools import *
    from tools.citation_tools import *
    from tools.impact_tools import *
    from tools.analysis_tools import *
    from tools.content_extraction_tools import *
    logger.info("All tool modules imported successfully")
except Exception as e:
    logger.error(f"Error importing tool modules: {str(e)}")

if __name__ == "__main__":
    logger.info("Starting paperscraper MCP server")
    # Initialize and run the server
    mcp.run(transport='stdio')