import argparse
import json
import random
import time
from datetime import datetime

from duckduckgo_search import DDGS

# Real Search for Questions (Simulating "People Also Ask")
def fetch_real_questions(topic):
    print(f"[*] Mining questions for: {topic}...")
    questions = []
    try:
        with DDGS() as ddgs:
            # Search for reddit questions
            query = f"site:reddit.com {topic} question"
            results = list(ddgs.text(query, max_results=5))
            for r in results:
                questions.append(r['title'])
    except Exception as e:
        print(f"[!] Question mining failed: {e}")
        questions = [
            f"Is a {topic} worth it?",
            f"How long does a {topic} last?",
            f"Cheaper alternatives to {topic}?"
        ]
    return questions or ["Why is this so expensive?", "Does it wobble?"]

def mock_search_trends(topic):
    # Keeping this mock for now as Volume requires paid API
    return [{"keyword": f"best {topic} 2026", "volume": 5000}]

def mock_reddit_scrape(topic):
     # Keeping sentiment mock for now
    return {
        "complaints": ["wobbly at max height", "instructions unclear", "shipping delayed"],
        "praises": ["solid build", "bamboo top texture", "quiet motor"],
        "top_brands": ["Uplift", "Flexispot", "IKEA"]
    }

from image_scout import fetch_product_image_url

def generate_brief(topic, trends, sentiment):
    # Fetch images for top brands
    brands_with_images = []
    for brand in sentiment["top_brands"]:
        # Search for "Brand + Topic" to be specific
        search_term = f"{brand} {topic}"
        image_url = fetch_product_image_url(search_term)
        brands_with_images.append({
            "name": brand,
            "image": image_url
        })

    # Mining real questions
    questions = fetch_real_questions(topic)

    brief = {
        "topic": topic,
        "generated_at": datetime.now().isoformat(),
        "seo_hook": f"The Scientific Guide to {trends[0]['keyword'].title()}",
        "target_audience": "Uncompromising professionals",
        "key_pain_points": sentiment["complaints"],
        "user_questions": questions, # NEW FIELD
        "recommended_brands": brands_with_images, 
        "structure": [
            "Introduction: The VettLab Standard",
            "Methodology: How We Test",
            "Deep Dive Reviews",
            "Buying Guide: What Matters",
            "FAQ: Real User Questions Answered"
        ]
    }
    return brief

def main():
    parser = argparse.ArgumentParser(description="TrendHunter: Research Content Topics")
    parser.add_argument("--topic", required=True, help="Topic to research (e.g., 'standing desk')")
    args = parser.parse_args()
    
    # 1. Trend Analysis
    trends = mock_search_trends(args.topic)
    
    # 2. Sentiment Analysis
    sentiment = mock_reddit_scrape(args.topic)
    
    # 3. Generate Brief
    brief = generate_brief(args.topic, trends, sentiment)
    
    # Output
    filename = f"data/brief_{args.topic.replace(' ', '_')}.json"
    with open(filename, "w") as f:
        json.dump(brief, f, indent=2)
        
    print(f"\n[+] Research complete! Brief saved to {filename}")
    print(json.dumps(brief, indent=2))

if __name__ == "__main__":
    main()
