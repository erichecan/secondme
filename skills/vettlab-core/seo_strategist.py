import argparse
import json
import random
from duckduckgo_search import DDGS

class SEOStrategist:
    def __init__(self, topic):
        self.topic = topic.lower()
        self.ddgs = DDGS()

    def get_long_tail_keywords(self):
        """Fetch real autocomplete suggestions."""
        print("    [*] Fetching semantic keywords...")
        keywords = []
        try:
            # simple suggestions
            results = self.ddgs.suggestions(self.topic)
            for r in results:
                keywords.append(r['phrase'])
        except Exception:
            pass
            
        # Fallback if empty
        if not keywords:
            keywords = [f"{self.topic} reviews", f"best {self.topic}", f"{self.topic} reddit"]
            
        print(f"    [+] Found {len(keywords)} semantic clusters.")
        return keywords[:5]

    def generate_clustering(self):
        print(f"[*] SEO Strategist planning content for: {self.topic}...")
        
        # 1. Semantic Expansion
        long_tails = self.get_long_tail_keywords()
        
        # 2. Structure Logic (Topic Cluster Model)
        # We ensure the outline targets the main keyword + secondary intents
        
        outline = [
             {"h2": "Introduction", "keywords": ["buying guide", "truth"]},
             {"h2": "The VettLab Data Matrix", "keywords": ["comparison", "specs"]},
        ]
        
        # Dynamic Section based on clusters
        # If we found "standing desk wobble", we make a section for it.
        for kw in long_tails:
            if "reddit" in kw: continue # Skip meta
            if "review" in kw: continue
            if "best" in kw: continue
            
            # Clean header
            header = kw.replace(self.topic, "").strip().title()
            if len(header) > 3:
                outline.append({"h2": header, "keywords": [kw]})

        # Standard Performance Pillars
        if "chair" in self.topic:
             outline.append({"h2": "Comfort & Ergonomics", "keywords": ["lumbar", "mesh"]})
        elif "desk" in self.topic:
             outline.append({"h2": "Stability Test", "keywords": ["wobble test"]})

        outline.append({"h2": "Real User Questions (FAQ)", "keywords": ["common problems"]})
        outline.append({"h2": "The Verdict", "keywords": ["final recommendation"]})
        
        # Save to file
        filename = f"skills/trend-hunter/data/outline_{self.topic.replace(' ', '_')}.json"
        with open(filename, "w") as f:
            json.dump(outline, f, indent=2)
            
        print(f"[+] SEO Outline Generated: {filename}")
        # print(json.dumps(outline, indent=2))

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--topic", required=True)
    args = parser.parse_args()
    
    seo = SEOStrategist(args.topic)
    seo.generate_clustering()
