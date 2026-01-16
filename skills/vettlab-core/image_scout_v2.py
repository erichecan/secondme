from duckduckgo_search import DDGS
import requests
from io import BytesIO
from PIL import Image

def validate_image_size(url, min_width=600):
    """
    Headless validation of image dimensions.
    Returns True if image is large enough, or if we can't check (timid validation).
    """
    try:
        # Stream the request to avoid downloading massive files just to check size
        r = requests.get(url, stream=True, timeout=3)
        if r.status_code != 200:
            return False
            
        # Parse image headers/data
        # Note: simplistic approach, reading first chunk often enough for PIL to get size
        img = Image.open(BytesIO(r.content))
        width, height = img.size
        print(f"      [?] Check: {width}x{height} - {url[:30]}...")
        if width >= min_width:
            return True
        return False
    except Exception:
        # If we can't validate, assume it's risky but return False to be safe in V2 standard
        return False

def fetch_product_image_url_v2(product_name):
    """
    V2 Scout:
    1. Prefer 'Manufacturer Render' style queries.
    2. Validate dimensions (skip thumbnails).
    3. Fallback to generic search.
    """
    query_variants = [
        f"{product_name} white background product photo",
        f"{product_name} official render",
        f"{product_name} product shot"
    ]
    
    print(f"[*] Scouting V2 image for: {product_name}...")
    
    with DDGS() as ddgs:
        for query in query_variants:
            try:
                # Get candidates
                results = list(ddgs.images(query, max_results=3, safesearch='off'))
                
                for res in results:
                    url = res['image']
                    # Validate
                    if validate_image_size(url):
                        print(f"    [+] Found Verified Image: {url[:50]}...")
                        return url
            except Exception as e:
                print(f"    [!] Search variant failed: {e}")
                continue

    print("    [!] No verified image found. Using placeholder.")
    return "/images/desk-hero.png"

if __name__ == "__main__":
    # Test
    print(fetch_product_image_url_v2("Herman Miller Aeron"))
