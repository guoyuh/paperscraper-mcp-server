"""Error handling utilities for paperscraper MCP server"""

class PaperscraperError(Exception):
    """Base exception for paperscraper MCP server"""
    pass

class SearchError(PaperscraperError):
    """Exception raised for errors in search operations"""
    pass

class DownloadError(PaperscraperError):
    """Exception raised for errors in download operations"""
    pass

class ValidationError(PaperscraperError):
    """Exception raised for validation errors"""
    pass

def handle_exception(func):
    """Decorator to handle exceptions in MCP tools"""
    async def wrapper(*args, **kwargs):
        try:
            return await func(*args, **kwargs)
        except Exception as e:
            # Log the error
            import logging
            logger = logging.getLogger(__name__)
            logger.error(f"Error in {func.__name__}: {str(e)}")
            # Return error information
            return {"error": f"An error occurred: {str(e)}"}
    return wrapper