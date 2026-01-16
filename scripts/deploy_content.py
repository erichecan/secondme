import shutil
import os
import sys

def deploy(topic_slug):
    source = f"skills/editorial-writer/draft_{topic_slug.replace('-', '_')}.tsx"
    # Actually writer.py outputs `draft_[topic_with_underscores].tsx`
    # Let's find the file more robustly
    
    files = [f for f in os.listdir("skills/editorial-writer") if f.startswith("draft_") and f.endswith(".tsx")]
    if not files:
        print("No draft found!")
        return

    # Pick the most recent
    latest_file = max([os.path.join("skills/editorial-writer", f) for f in files], key=os.path.getctime)
    
    target_dir = f"websites/furniture-mag/app/reviews/{topic_slug}"
    if not os.path.exists(target_dir):
        os.makedirs(target_dir)
        
    target_file = f"{target_dir}/page.tsx"
    
    shutil.copy(latest_file, target_file)
    print(f"Deployed {latest_file} to {target_file}")

if __name__ == "__main__":
    deploy(sys.argv[1])
