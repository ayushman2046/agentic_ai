# app/tools/wiki_tool.py
import requests
from app.tools.base_tool import Tool

class WikiTool(Tool):
    capability = "wiki"

    def __init__(self):
        self.name = "wikipedia"
        self.required = "topic"
        self.description = "Fetches a short summary from Wikipedia."

    def run(self, query: str):
        url = "https://en.wikipedia.org/w/api.php"
        params = {
            "action": "query",
            "prop": "extracts",
            "exintro": True,
            "explaintext": True,
            "format": "json",
            "titles": query
        }
        try:
            response = requests.get(url, params=params, timeout=5).json()
            pages = response["query"]["pages"]
            page = next(iter(pages.values()))
            extract = page.get("extract", "No summary found.")
            return extract
        except Exception as e:
            return f"Failed to fetch Wikipedia summary: {str(e)}"
