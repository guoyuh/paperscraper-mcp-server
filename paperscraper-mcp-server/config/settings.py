# Configuration settings for paperscraper MCP server

# Logging configuration
LOG_LEVEL = "INFO"
LOG_FORMAT = "%(asctime)s - %(levelname)s - %(message)s"

# Default values for search parameters
DEFAULT_NUM_RESULTS = 10
DEFAULT_FIELDS = ["title", "authors", "date", "abstract", "journal", "doi"]

# Timeout settings
REQUEST_TIMEOUT = 60
DOWNLOAD_TIMEOUT = 120