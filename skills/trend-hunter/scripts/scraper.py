import requests
from bs4 import BeautifulSoup
import urllib.parse
import json
import time
import random

def search_google(query, num_results=5):
    """
    Scrapes Google Search results using standard requests with headers.
    Note: extensive usage will trigger captchas. This is a "Lite" version of Option A.
    """
    print(f"[*] Scraping Google for: {query}")
    
    headers = {
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }
    
    url = f"https://www.google.com/search?q={urllib.parse.quote(query)}&num={num_results}"
    
    try:
        response = requests.get(url, headers=headers, timeout=10)
        if response.status_code != 200:
            print(f"[!] Blocked by Google (Status {response.status_code}). Using fallback data.")
            return []
            
        soup = BeautifulSoup(response.text, "html.parser")
        results = []
        
        # Standard desktop Google search result selector (often changes)
        # Trying a generic approach for 'g' class div
        for g in soup.select("div.g")[:num_results]:
            title_el = g.select_one("h3")
            link_el = g.select_one("a")
            snippet_el = g.select_one("div[style*='-webkit-line-clamp']") or g.select_one("span.st") # Fallbacks
            
            if title_el and link_el:
                results.append({
                    "title": title_el.get_text(),
                    "link": link_el['href'],
                    "snippet": snippet_el.get_text() if snippet_el else ""
                })
                
        return results

    except Exception as e:
        print(f"[!] Scraping failed: {e}")
        return []

if __name__ == "__main__":
    # Test
    data = search_google("best standing desk 2026 reddit")
    print(json.dumps(data, indent=2))
