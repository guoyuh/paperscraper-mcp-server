from typing import Any, List, Dict, Optional, Union
import asyncio
import logging
import argparse
from mcp.server.fastmcp import FastMCP
from config.logging_config import setup_logging

# Set up logging
setup_logging()
logger = logging.getLogger(__name__)

# Initialize FastMCP server
mcp = FastMCP("paperscraper")

# Import all tool modules to register their tools
try:
    import tools.pubmed_tools as pubmed_tools
    import tools.arxiv_tools as arxiv_tools
    import tools.xrxiv_tools as xrxiv_tools
    import tools.pdf_tools as pdf_tools
    import tools.citation_tools as citation_tools
    import tools.impact_tools as impact_tools
    import tools.analysis_tools as analysis_tools
    import tools.content_extraction_tools as content_extraction_tools

    # Register tools with the shared MCP instance
    pubmed_tools.register_tools(mcp)
    arxiv_tools.register_tools(mcp)
    xrxiv_tools.register_tools(mcp)
    pdf_tools.register_tools(mcp)
    citation_tools.register_tools(mcp)
    impact_tools.register_tools(mcp)
    analysis_tools.register_tools(mcp)
    content_extraction_tools.register_tools(mcp)

    logger.info("All tool modules imported and registered successfully")
except Exception as e:
    logger.error(f"Error importing tool modules: {str(e)}")
    import traceback
    logger.error(f"Traceback: {traceback.format_exc()}")

def main():
    parser = argparse.ArgumentParser(description="Paperscraper MCP Server")
    parser.add_argument(
        "--transport",
        choices=["stdio", "sse"],
        default="sse",
        help="Transport method (default: stdio)"
    )
    parser.add_argument(
        "--host",
        default="127.0.0.1",
        help="Host for SSE server (default: 127.0.0.1)"
    )
    parser.add_argument(
        "--port",
        type=int,
        default=8002,
        help="Port for SSE server (default: 8002)"
    )

    args = parser.parse_args()

    logger.info(f"Starting paperscraper MCP server with {args.transport} transport")

    if args.transport == "stdio":
        # Run with stdio transport (for Claude Desktop)
        mcp.run(transport='stdio')
    elif args.transport == "sse":
        # Run with SSE transport (for Dify)
        import uvicorn
        app = mcp.sse_app()
        uvicorn.run(
            app,
            host=args.host,
            port=args.port,
            log_level="info"
        )

if __name__ == "__main__":
    main()