import os
import requests
from bs4 import BeautifulSoup
from dotenv import load_dotenv
from langchain_core.tools import tool
from tavily import TavilyClient
load_dotenv()
tavily_client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))
@tool
def web_search(query: str) -> str:
    """Search the web for recent and reliable information on a topic. Returns Titles, URLs, and snippets."""
    try:
        results = tavily_client.search(query=query, max_results=4)
        out = []
        for r in results.get("results", []):
            out.append(
                f"Title: {r['title']}\nURL: {r['url']}\nSnippet: {r['content'][:350]}\n"
            )
        return "\n----\n".join(out)
    except Exception as e:
        return f"Error performing search: {str(e)}"
@tool
def scrape_url(url: str) -> str:
    """Scrape and return clean text content from a given URL for deeper reading."""
    try:
        resp = requests.get(url, timeout=10, headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        })
        soup = BeautifulSoup(resp.text, "html.parser")

        for tag in soup(["script", "style", "nav", "footer", "header", "aside"]):
            tag.decompose()

        clean_text = soup.get_text(separator=" ", strip=True)
        return clean_text[:4000]
    except Exception as e:
        return f"Could not scrape URL: {str(e)}"