from duckduckgo_search import DDGS
import time
import random

def fetch_product_image_url(product_name):
    """
    Searches DuckDuckGo Images for a product photo.
    Returns the first valid URL or a fallback placeholder.
    """
    query = f"{product_name} white background product photo"
    print(f"[*] Scouting image for: {product_name}...")
    
    try:
        with DDGS() as ddgs:
            # Search for 1 image
            results = list(ddgs.images(
                query, 
                max_results=1, 
                safesearch='on',
                type_image='photo' # Prefer photos over clipart
            ))
            
            if results and len(results) > 0:
                image_url = results[0]['image']
                print(f"    -> Found: {image_url[:50]}...")
                return image_url
            else:
                print("    -> No image found. Using placeholder.")
                return "/images/desk-hero.png"
                
    except Exception as e:
        print(f"    [!] Image search failed: {e}")
        return "/images/desk-hero.png"

if __name__ == "__main__":
    # Test
    print(fetch_product_image_url("Uplift V2 Standing Desk"))
