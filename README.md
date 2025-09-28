# paperscraper MCP Server

🔍 Enable AI assistants to search, retrieve, and analyze academic papers from multiple sources through a simple MCP interface.

The paperscraper MCP Server provides a bridge between AI assistants and multiple academic literature repositories through the Model Context Protocol (MCP). It allows AI models to search for scientific articles, access their metadata, download PDFs, retrieve citations, and perform deep analysis in a programmatic way.

## ✨ Core Features

- 🔎 **Multi-source Search**: Query papers from PubMed, arXiv, bioRxiv, medRxiv, and chemRxiv ✅
- 🚀 **Efficient Retrieval**: Fast access to paper metadata ✅
- 📊 **Metadata Access**: Retrieve detailed metadata for specific papers ✅
- 📄 **PDF Download**: Download full-text PDF content ✅
- 📚 **Citation Retrieval**: Get citation counts from multiple sources ✅
- 📈 **Impact Factors**: Retrieve journal impact factors ✅
- 📊 **Data Analysis**: Perform analysis and generate plots ✅
- 🧠 **Deep Analysis**: Comprehensive analysis of paper collections ✅

## 🚀 Quick Start

### Prerequisites

- Python 3.10+ (Currently running Python 3.9.23 - please upgrade)
- paperscraper library
- FastMCP library

Note: The MCP library requires Python 3.10 or higher. Please upgrade your Python version to use this server.

### Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd paperscraper-mcp-server
   ```

2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## 📊 Usage

Start the MCP server:

```bash
python server.py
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

## 🛠 MCP Tools

The paperscraper MCP Server provides the following tools:

### Literature Search Tools
1. `search_pubmed_papers`: Search for articles on PubMed using keywords
2. `search_pubmed_advanced`: Perform an advanced search for articles on PubMed
3. `search_arxiv_papers`: Search for papers on arXiv using keywords
4. `search_arxiv_advanced`: Perform an advanced search on arXiv
5. `search_biorxiv_papers`: Search for papers on bioRxiv using keywords
6. `search_medrxiv_papers`: Search for papers on medRxiv using keywords
7. `search_chemrxiv_papers`: Search for papers on chemRxiv using keywords

### Download Tools
8. `download_paper_pdf`: Download a paper PDF using its metadata
9. `download_papers_batch`: Download PDFs for multiple papers from a dump file

### Metadata Tools
10. `get_paper_citations_by_doi`: Get citation count for a paper using its DOI
11. `get_paper_citations_by_title`: Get citation count for a paper using its title
12. `get_journal_impact_factor`: Get the impact factor for a journal
13. `get_multiple_journal_impact_factors`: Get impact factors for multiple journals

### Analysis Tools
14. `analyze_papers_batch`: Perform batch analysis on a collection of papers
15. `generate_wordcloud`: Generate a word cloud from paper abstracts
16. `plot_publication_trends`: Plot publication trends over time

### Searching Papers

You can ask the AI assistant to search for papers using queries like:
```
Can you search PubMed for recent papers about CRISPR?
```

### Getting Paper Details

Once you have paper metadata, you can ask for more details:
```
Can you download the PDF for this paper?
```

### Analyzing Papers

You can request analysis of a paper collection:
```
Can you generate a word cloud from these paper abstracts?
```

## 📁 Project Structure

- `server.py`: The main MCP server implementation using FastMCP
- `tools/`: Contains tool implementations for different paper sources
  - `pubmed_tools.py`: PubMed search tools
  - `arxiv_tools.py`: arXiv search tools
  - `xrxiv_tools.py`: Preprint server search tools (bioRxiv, medRxiv, chemRxiv)
  - `pdf_tools.py`: PDF download tools
  - `citation_tools.py`: Citation retrieval tools
  - `impact_tools.py`: Journal impact factor tools
  - `analysis_tools.py`: Data analysis and plotting tools
- `config/`: Configuration files
- `utils/`: Utility functions for error handling, validation, etc.

## 🔧 Dependencies

- Python 3.10+
- FastMCP
- paperscraper
- asyncio
- pandas
- pydantic

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.
@jannisborn : paperscraper

## 📄 License

This project is licensed under the MIT License.

## ⚠️ Disclaimer

This tool is for research purposes only. Please respect the terms of service of the various academic databases and use this tool responsibly.