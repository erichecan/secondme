import argparse
import os
import shutil
import subprocess
import sys

class Publisher:
    def __init__(self, file_path, slug):
        self.file_path = file_path
        self.slug = slug.lower().replace(" ", "-")
        self.target_dir = f"projects/vettlab/app/reviews/{self.slug}"
        self.target_file = f"{self.target_dir}/page.tsx"

    def deploy(self):
        print(f"[*] Publishing '{self.file_path}' to '/reviews/{self.slug}'...")
        
        if not os.path.exists(self.file_path):
            print(f"[!] Error: Draft file '{self.file_path}' not found.")
            return False

        # 1. Create Directory
        os.makedirs(self.target_dir, exist_ok=True)
        
        # 2. Move File
        shutil.move(self.file_path, self.target_file)
        print(f"[+] File deployed to: {self.target_file}")
        
        # 3. Trigger Build Verification (Optional)
        # print("[*] Verifying Build...")
        # try:
        #     subprocess.run(["npm", "run", "build"], cwd="websites/furniture-mag", check=True)
        #     print("[+] Build Verification Passed.")
        # except subprocess.CalledProcessError:
        #     print("[!] Build Failed! Rolling back...")
        #     # Rollback logic here
        #     return False

        print(f"[SUCCESS] Article is live at: http://localhost:3002/reviews/{self.slug}")
        return True

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--file", required=True)
    parser.add_argument("--slug", required=True)
    args = parser.parse_args()
    
    publisher = Publisher(args.file, args.slug)
    publisher.deploy()
