#!/usr/bin/env python3
"""
Hello World Automation: Fetch Quote
Equivalent to an n8n workflow: [HTTP Request] -> [Data Transformation] -> [File Append]
"""

import json
import os
from datetime import datetime
import urllib.request
from pathlib import Path

# 1. Setup Paths (The "Environment Variables")
SCRIPT_DIR = Path(__file__).parent
OUTPUT_FILE = SCRIPT_DIR.parent / "references" / "quotes_log.md"

def fetch_quote():
    """
    Node 1: HTTP Request
    Fetches a random quote from a public API.
    """
    url = "https://dummyjson.com/quotes/random" # Reliable free API
    print(f"➜ Fetching quote from {url}...")
    
    try:
        with urllib.request.urlopen(url) as response:
            data = json.loads(response.read().decode())
            return data
    except Exception as e:
        print(f"Error fetching quote: {e}")
        return None

def format_quote(quote_data):
    """
    Node 2: Data Transformation
    Formats the JSON data into a Markdown string.
    """
    if not quote_data:
        return None
        
    quote = quote_data.get('quote', 'No quote found')
    author = quote_data.get('author', 'Unknown')
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    return f"## [{timestamp}] {author}\n> {quote}\n\n"

def save_to_file(content):
    """
    Node 3: Write File
    Appends the formatted string to a markdown file.
    """
    if not content:
        return

    # Ensure directory exists
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    
    with open(OUTPUT_FILE, "a", encoding="utf-8") as f:
        f.write(content)
    
    print(f"✔ Saved quote to {OUTPUT_FILE}")

def main():
    print("--- Starting Workflow ---")
    
    # Execute the workflow nodes
    data = fetch_quote()
    formatted_text = format_quote(data)
    save_to_file(formatted_text)
    
    print("--- Workflow Completed ---")

if __name__ == "__main__":
    main()
