import argparse
import re
import sys

class ContentQAOfficer:
    def __init__(self, file_path):
        self.file_path = file_path
        self.fluff_patterns = [
            r"game changer",
            r"fast-paced world",
            r"look no further",
            r"bang for your buck",
            r"ensure that", # Often lazy writing
            r"conclusion", # We want 'Verdict'
        ]
        self.placeholder_patterns = [
            r"lorem ipsum",
            r"insert data here",
            r"TODO",
            r"\[Insert.*?\]", # Specific bracket placeholders
            r"\[Replace.*?\]"
        ]
        self.required_components = [
            "ComparisonTable",
            "VibeCard",
            "AdUnit",
            "metadata"
        ]

    def review(self):
        print(f"[*] QA Reviewing: {self.file_path}...")
        
        try:
            with open(self.file_path, "r") as f:
                content = f.read()
        except FileNotFoundError:
            print(f"[!] File not found: {self.file_path}")
            return False

        errors = []

        # 1. Fluff Check
        for pattern in self.fluff_patterns:
            matches = re.findall(pattern, content, re.IGNORECASE)
            if matches:
                errors.append(f"Tone Violation: Found cliché '{matches[0]}' {len(matches)} times.")

        # 2. Integrity Check (Placeholders)
        for pattern in self.placeholder_patterns:
            matches = re.findall(pattern, content, re.IGNORECASE)
            if matches:
                 errors.append(f"Integrity Violation: Found placeholder '{matches[0]}'.")

        # 3. Component Check
        for comp in self.required_components:
            if comp not in content:
                errors.append(f"Structure Error: Missing required component <{comp} />.")

        # 4. Length Check (Basic)
        if len(content) < 1000:
             errors.append("Quality Error: Content too short (< 1000 chars). VettLab standards require depth.")

        # Report
        if errors:
            print("\n[!] QA FAILED (REJECTED):")
            for e in errors:
                print(f"    ❌ {e}")
            return False
        else:
            print("\n[+] QA PASSED (APPROVED).")
            print("    ✅ Tone is clean.")
            print("    ✅ Components are valid.")
            print("    ✅ No placeholders detected.")
            return True

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--file", required=True)
    args = parser.parse_args()
    
    qa = ContentQAOfficer(args.file)
    success = qa.review()
    
    if not success:
        sys.exit(1)
