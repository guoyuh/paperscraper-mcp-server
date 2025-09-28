# paperscraper MCP Server - Development Plan

## Project Overview
The paperscraper MCP Server provides a bridge between AI assistants and multiple academic literature repositories through the Model Context Protocol (MCP). It allows AI models to search for scientific articles, access their metadata, download PDFs, retrieve citations, and perform deep analysis in a programmatic way.

## Completed Tasks

### 1. Project Structure Verification
- ✅ Verified existing project structure
- ✅ Identified and fixed import errors in tool modules
- ✅ Confirmed all required directories exist (config, tools, utils, tests)

### 2. Core Framework Implementation
- ✅ Implemented core MCP server framework with FastMCP
- ✅ Fixed server startup issues
- ✅ Verified all tool modules can be imported successfully

### 3. Library Compatibility Updates
- ✅ Updated analysis_tools.py to work with current paperscraper library functions
- ✅ Fixed import statements to match available functions in paperscraper.plotting and paperscraper.postprocessing
- ✅ Updated function calls to match current API signatures

### 4. Search Tool Implementation
- ✅ PubMed search tools (search_pubmed_papers, search_pubmed_advanced)
- ✅ arXiv search tools (search_arxiv_papers, search_arxiv_advanced)
- ✅ Preprint server search tools (bioRxiv, medRxiv, chemRxiv)
- ✅ Fixed parameter passing to match current paperscraper API

### 5. PDF Download Tools
- ✅ Implemented download_paper_pdf function
- ✅ Implemented download_papers_batch function

### 6. Citation Retrieval Tools
- ✅ Implemented get_paper_citations_by_doi function
- ✅ Implemented get_paper_citations_by_title function

### 7. Journal Impact Factor Tools
- ✅ Implemented get_journal_impact_factor function
- ✅ Implemented get_multiple_journal_impact_factors function

### 8. Data Analysis and Plotting Tools
- ✅ Implemented analyze_papers_batch function
- ✅ Implemented plot_comparison_chart function
- ✅ Updated to use available paperscraper plotting functions

### 9. Requirements and Setup
- ✅ Updated pyproject.toml to require Python 3.10+
- ✅ Updated requirements.txt to include MCP library
- ✅ Verified all dependencies are correctly specified

### 10. Testing
- ✅ Created test_tools.py to verify individual tool functionality
- ✅ Verified PubMed search tools work correctly
- ✅ Verified arXiv search tools work correctly
- ✅ Verified analysis tools work correctly

### 11. Content Extraction Tools
- ✅ Implemented extract_pdf_content function for PDF text extraction
- ✅ Implemented download_and_extract_paper function for downloading and extracting papers
- ✅ Implemented download_xml_paper function for downloading XML versions of papers
- ✅ Added PyPDF2 dependency to requirements.txt
- ✅ Created test_content_extraction_tools.py for testing new tools
- ✅ Updated documentation with new tools and example queries

## Remaining Tasks

### 1. Configuration and Logging Systems
- Implement more sophisticated configuration management
- Enhance logging with more detailed information
- Add configuration file support for customization

### 2. Error Handling and Validation
- Implement comprehensive error handling across all tools
- Add more detailed input validation
- Provide better error messages for users

### 3. Documentation
- Create detailed documentation for all MCP tools
- Document server implementation details
- Provide usage examples for each tool

## How to Start the MCP Server

### For Claude Desktop (stdio transport)
1. Ensure you're in the correct conda environment (MCP) with Python 3.10 or higher
2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Start the MCP server:
   ```bash
   python server.py
   ```

### For Dify Platform (SSE transport)
1. Ensure you're in the correct conda environment (MCP) with Python 3.10 or higher
2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Start the MCP server with SSE transport:
   ```bash
   python server_sse.py --transport sse --host 0.0.0.0 --port 8002
   ```

## Testing the Server

1. To run the basic server test:
   ```bash
   python test_server.py
   ```

2. To run tool-specific tests:
   ```bash
   python tests/test_tools.py
   ```

## Usage with Claude Desktop

Add this configuration to your `claude_desktop_config.json`:

(Mac OS)
```json
{
  "mcpServers": {
    "paperscraper": {
      "command": "python",
      "args": ["-m", "paperscraper-mcp-server"]
      }
  }
}
```

(Windows version):
```json
{
  "mcpServers": {
    "paperscraper": {
      "command": "C:\\Users\\YOUR\\PATH\\miniconda3\\envs\\mcp_server\\python.exe",
      "args": [
        "D:\\code\\YOUR\\PATH\\paperscraper-mcp-server\\server.py"
      ],
      "env": {},
      "disabled": false,
      "autoApprove": []
    }
  }
}
```

## Integration with Dify Platform

To integrate with your Dify platform:

1. Start the paperscraper MCP server with SSE transport:
   ```bash
   python server_sse.py --transport sse --host 0.0.0.0 --port 8002
   ```

2. In your Dify platform, configure the MCP connection with the following settings:
   ```json
   {
     "paperscraper_mcp_server": {
       "url": "http://YOUR_SERVER_IP:8002/sse",
       "headers": {},
       "timeout": 60,
       "sse_read_timeout": 300
     }
   }
   ```

   Replace `YOUR_SERVER_IP` with the actual IP address of your server where the paperscraper MCP server is running.

3. If you're running Dify in Docker on the same server, you can use:
   ```json
   {
     "paperscraper_mcp_server": {
       "url": "http://host.docker.internal:8002/sse",
       "headers": {},
       "timeout": 60,
       "sse_read_timeout": 300
     }
   }
   ```

## Available Tools

1. `search_pubmed_papers`: Search for articles on PubMed using keywords
2. `search_pubmed_advanced`: Perform an advanced search for articles on PubMed
3. `search_arxiv_papers`: Search for papers on arXiv using keywords
4. `search_arxiv_advanced`: Perform an advanced search on arXiv
5. `search_biorxiv_papers`: Search for papers on bioRxiv using keywords
6. `search_medrxiv_papers`: Search for papers on medRxiv using keywords
7. `search_chemrxiv_papers`: Search for papers on chemRxiv using keywords
8. `download_paper_pdf`: Download a paper PDF using its metadata
9. `download_papers_batch`: Download PDFs for multiple papers from a dump file
10. `get_paper_citations_by_doi`: Get citation count for a paper using its DOI
11. `get_paper_citations_by_title`: Get citation count for a paper using its title
12. `get_journal_impact_factor`: Get the impact factor for a journal
13. `get_multiple_journal_impact_factors`: Get impact factors for multiple journals
14. `analyze_papers_batch`: Perform batch analysis on a collection of papers
15. `plot_comparison_chart`: Plot a comparison chart between two columns
16. `extract_pdf_content`: Extract text content from a PDF file
17. `download_and_extract_paper`: Download a paper PDF and extract its content
18. `download_xml_paper`: Download a paper XML file using its metadata

## Example Queries

### Searching Papers
```
Can you search PubMed for recent papers about CRISPR?
```

### Getting Paper Details
```
Can you download the PDF for this paper?
```

### Analyzing Papers
```
Can you analyze these papers and show me the results?
```

### Extracting Paper Content
```
Can you extract the content from this PDF file?
```

### Downloading and Extracting Papers
```
Can you download and extract the content from this paper?
```

### Downloading XML Papers
```
Can you download the XML version of this paper?
```


Rules for Keyword Formatting

1. AND Logic: Items in the outer list are treated as AND conditions
2. OR Logic: If an item is a list itself, its elements are treated as OR conditions (synonyms)
3. String Items: Simple string items are treated as individual keywords

Examples

1. Single keyword search:
keywords = ["machine learning"]
2. Multiple keywords with AND logic:
keywords = ["machine learning", "natural language processing", "transformer"]
2. This searches for papers containing ALL three terms.
3. Using synonyms with OR logic:
keywords = [["covid-19", "coronavirus", "sars-cov-2"], "vaccine"]
3. This searches for papers containing ("covid-19" OR "coronavirus" OR "sars-cov-2") AND "vaccine".
4. Complex combination:
keywords = [
    ["artificial intelligence", "machine learning"],
    ["medical imaging", "radiology"],
    "diagnosis"
]
4. This searches for papers containing
("artificial intelligence" OR "machine learning")
AND ("medical imaging" OR "radiology")
AND "diagnosis".

Key Points

- The outer list represents AND-separated concepts
- Inner lists represent OR-separated synonyms for a concept
