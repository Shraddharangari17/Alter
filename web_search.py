import requests
from bs4 import BeautifulSoup

def web_search_and_summarize(query: str) -> str:
    url = f"https://duckduckgo.com/html/?q={query}"
    page = requests.get(url, headers={"User-Agent": "Mozilla/5.0"})

    soup = BeautifulSoup(page.text, "html.parser")
    results = soup.select(".result__snippet")

    if not results:
        return "I couldn't find anything on the web."

    # Take top result
    text = results[0].get_text()
    return f"Here's what I found: {text}"
