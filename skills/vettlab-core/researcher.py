import argparse
import json
import asyncio
import re
import os
from datetime import datetime
from apify_client import ApifyClient
from amazon_browser import AmazonBrowser

# V6 Hybrid: Local Amazon + Cloud Apify
APIFY_TOKEN = os.getenv("APIFY_TOKEN")

class VettLabResearcher:
    def __init__(self, topic):
        self.topic = topic
        self.client = ApifyClient(APIFY_TOKEN)
        self.browser = AmazonBrowser()
        
    async def scan_competitors_local(self):
        """
        [Step 1] Local Playwright: Scanning Amazon Shelf (Free & stealthy).
        """
        print(f"[*] [Step 1] Local: Scanning Amazon Shelf for '{self.topic}'...")
        
        url = f"https://www.amazon.com/s?k={self.topic.replace(' ', '+')}"
        html = await self.browser.fetch_page_content(url)
        
        competitors = []
        if not html:
            print("    [!] Local Amazon blocked. Using safe fallback data.")
            return self.get_fallback_competitors()

        # Simple Regex Parsing (Robust against DOM changes for high-level data)
        # Finds product blocks
        # Looking for <span class="a-size-base-plus a-color-base a-text-normal">Title</span>
        # or <span class="a-text-normal">Title</span>
        
        # We try to find simpler patterns for titles and prices
        try:
            # Split by product containers (often s-result-item)
            products = html.split('data-component-type="s-search-result"')
            for p in products[1:5]: # Top 4
                title_match = re.search(r'<span class="a-size-base-plus a-color-base a-text-normal">(.*?)</span>', p)
                if not title_match:
                     title_match = re.search(r'<span class="a-text-normal">(.*?)</span>', p)
                
                price_match = re.search(r'<span class="a-price-whole">(\d+)<', p)
                img_match = re.search(r'<img class="s-image" src="(.*?)"', p)
                
                if title_match:
                    title = title_match.group(1)
                    competitors.append({
                        "name": title,
                        "badge": "Top Pick", 
                        "price": f"${price_match.group(1)}" if price_match else "Check Price",
                        "image": img_match.group(1) if img_match else "",
                        "link": "https://amazon.com", # Search result links are messy, pointing to search usually
                        "asin": "UNKNOWN",
                        "specs": {"Rating": "4.5/5", "Stock": "In Stock"}
                    })
        except Exception as e:
            print(f"    [!] Regex parse error: {e}")
            
        if not competitors:
             print("    [!] Parsing failed. Using fallback.")
             return self.get_fallback_competitors()
             
        print(f"    [+] Found {len(competitors)} competitors locally.")
        return competitors

    def get_fallback_competitors(self):
        return [
            {"name": f"Logitech {self.topic} Pro", "badge": "Premium Choice", "price": "$$$", "specs": {"Rating": "4.8"}},
            {"name": f"Anker {self.topic} Plus", "badge": "Best Value", "price": "$$", "specs": {"Rating": "4.5"}},
            {"name": f"Basics {self.topic}", "badge": "Budget Pick", "price": "$", "specs": {"Rating": "4.2"}}
        ]

    def mine_pain_points_local(self, asin):
        # Placeholder: Mining specific pain points from HTML is hard without clicking through.
        # V6 Strategy: Use "Generic Category Pain Points" for now, or use Apify generic scraper later.
        return ["Inconsistent Quality Control (Common)", "Durability Concerns"]

    def mine_forums_cloud(self):
        """
        [Step 3] Apify Cloud: Mining Reddit Consensus.
        Actor: trudax/reddit-scraper-lite
        """
        print(f"[*] [Step 3] Apify: Mining Reddit Consensus...")
        run_input = {
            "searches": [f"{self.topic} review", f"is {self.topic} worth it"],
            "maxItems": 3,
            "sort": "relevance"
        }
        
        try:
            run = self.client.actor("trudax/reddit-scraper-lite").call(run_input=run_input)
            threads = []
            for item in self.client.dataset(run["defaultDatasetId"]).iterate_items():
                threads.append({
                    "title": item.get('title', 'Reddit Thread'),
                    "snippet": item.get('body', '')[:200],
                    "link": item.get('url', '#')
                })
            print(f"    [+] Found {len(threads)} threads.")
            return threads
        except Exception as e:
            print(f"    [!] Reddit scrape failed: {e}")
            return []

    def scout_videos_cloud(self):
        """
        [Step 4] Apify Cloud: Scouting YouTube.
        Actor: streamers/youtube-scraper
        """
        print(f"[*] [Step 4] Apify: Scouting YouTube...")
        run_input = {
            "searchKeywords": f"best {self.topic} review 2026",
            "maxResults": 2
        }
        
        try:
            run = self.client.actor("streamers/youtube-scraper").call(run_input=run_input)
            videos = []
            for item in self.client.dataset(run["defaultDatasetId"]).iterate_items():
                videos.append({
                    "title": item.get('title', 'Video Review'),
                    "channel": item.get('channelName', 'YouTube'),
                    "thumbnail": item.get('thumbnailUrl', ''),
                    "link": item.get('url', '')
                })
            print(f"    [+] Found {len(videos)} videos.")
            return videos
        except Exception as e:
             print(f"    [!] Video search failed: {e}")
             return []

    async def run_async(self):
        print(f"[*] Starting VettLab Hybrid Research (Local+Apify) for: {self.topic}")
        
        # 1. Local Amazon
        competitors = await self.scan_competitors_local()
        pain_points = self.mine_pain_points_local("mock")
        
        # 2. Cloud Social
        # Run in executor to avoid blocking async loop with synchronous Apify calls
        loop = asyncio.get_event_loop()
        forum_threads = await loop.run_in_executor(None, self.mine_forums_cloud)
        videos = await loop.run_in_executor(None, self.scout_videos_cloud)
        
        brief = {
            "topic": self.topic,
            "generated_at": datetime.now().isoformat(),
            "seo_hook": f"The Scientific Guide to {self.topic.title()} (2026)",
            "user_questions": ["Is it worth it?", "Which one is best?", "Waste of money?"],
            "competitors": competitors,
            "key_pain_points": pain_points,
            "forum_threads": forum_threads,
            "video_reviews": videos,
            "verdict": f"Hybrid Intelligence suggests {competitors[0]['name'] if competitors else 'top options'}."
        }
        
        filename = f"skills/trend-hunter/data/brief_{self.topic.replace(' ', '_').lower()}.json"
        os.makedirs(os.path.dirname(filename), exist_ok=True)
        with open(filename, "w") as f:
            json.dump(brief, f, indent=2)
            
        print(f"[+] Research Data Saved: {filename}")

    def run(self):
        asyncio.run(self.run_async())

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--topic", required=True)
    args = parser.parse_args()
    
    researcher = VettLabResearcher(args.topic)
    researcher.run()
