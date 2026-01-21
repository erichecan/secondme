import argparse
import sys
from duckduckgo_search import DDGS

# Mocking the original scout import since we are redefining logic here inline for the new strategy
# from image_scout_v2 import fetch_product_image_url_v2

class VisualDirector:
    def __init__(self, topic):
        self.topic = topic
        self.ddgs = DDGS()
        
    def scout_amazon_real_shot(self):
        """
        Phase 1: Scout Amazon for Real Product Shots.
        Strictly looks for images indexed from amazon.com.
        """
        print(f"[*] Visual Director scouting Amazon assets for: {self.topic}")
        query = f"site:amazon.com {self.topic} product image"
        
        try:
            # We assume DDGS.images returns a list of dicts with 'image' url
            results = list(self.ddgs.images(query, max_results=5, safesearch='off'))
            
            for res in results:
                url = res['image']
                # Basic validation: ensure it looks like an image source
                if "media-amazon" in url or "ssl-images-amazon" in url:
                    print(f"    [+] Found Amazon Official: {url[:60]}...")
                    return url
                    
            print("    [!] No official Amazon image found. Using best available fallback.")
            if results:
                return results[0]['image']
                
        except Exception as e:
            print(f"    [!] detailed search failed: {e}")

        return "/images/placeholders/product_placeholder.png"

    def generate_lifestyle_prompts(self):
        """
        Phase 2: Generate 'Nano Banana Pro' Style Prompts.
        Focus on realism, messy context, and specific lighting.
        """
        # Logic to determine scene based on topic
        scene_context = "modern home office"
        if "chair" in self.topic:
            action = "person sitting comfortably, visible lumbar support"
        elif "desk" in self.topic:
            action = "dual monitors setup, coffee cup, messy papers, cable management visible"
        else:
            action = "product in use, daylight, natural shadows"

        # The 'Nano Banana Pro' style prompt construction
        prompt = (
            f"RAW photo of {self.topic}, {scene_context}, {action}. "
            f"shot on sony a7r iv, 85mm f/1.8, soft natural window light, "
            f"ultra realistic texture, authentic clutter, no plastic smoothness, "
            f"film grain, high fidelity --style raw"
        )
        
        print(f"    [+] Generated Lifestyle Prompt: \"{prompt[:80]}...\"")
        return prompt

    def run(self):
        # 1. Get the "Hard Truth" Image (Product White/Amazon Background)
        hero_url = self.scout_amazon_real_shot()
        
        # 2. Generate the "Emotional Context" Image (Lifestyle)
        lifestyle_prompt = self.generate_lifestyle_prompts()
        
        print("\n--- Visual Assets Manifest (Bill of Materials) ---")
        print(f"1. [HERO] Amazon Real Shot: {hero_url}")
        print(f"2. [LIFESTYLE] GenAI Prompt: {lifestyle_prompt}")
        
        # In a fully autonomous loop, we would call the generation API here.
        # For now, we output the manifest.

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--topic", required=True)
    args = parser.parse_args()
    
    director = VisualDirector(args.topic)
    director.run()
