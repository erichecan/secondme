import argparse
import subprocess
import sys
import os

class TopicOrchestrator:
    def __init__(self, topic):
        self.topic = topic
        self.python = sys.executable
        self.cwd = os.getcwd()

    def run_step(self, step_name, command):
        print(f"\n[*] --- Orchestrator: Starting {step_name} ---")
        try:
            # We use subprocess.run to execute the other scripts in the same environment
            subprocess.run(command, shell=True, check=True, cwd=self.cwd)
            print(f"[+] {step_name} Completed Successfully.")
            return True
        except subprocess.CalledProcessError:
            print(f"[!] {step_name} FAILED. Halting Pipeline.")
            return False

    def start_pipeline(self):
        topic_safe = self.topic.replace(" ", "_")
        slug = self.topic.replace(" ", "-").lower()
        
        # 1. SEO Strategy
        if not self.run_step("SEO Strategist", f"{self.python} skills/vettlab-core/seo_strategist.py --topic '{self.topic}'"): return

        # 2. Research (TrendHunter)
        if not self.run_step("TrendHunter Research", f"{self.python} skills/vettlab-core/researcher.py --topic '{self.topic}'"): return

        # 3. Visuals (Visual Director)
        if not self.run_step("Visual Director", f"{self.python} skills/vettlab-core/visual_director.py --topic '{self.topic}'"): return

        # 4. Writing (Editorial Writer)
        # Note: Capture output to file
        draft_file = f"draft_{topic_safe}.tsx"
        brief_file = f"skills/trend-hunter/data/brief_{topic_safe}.json"
        
        # Generator prints to stderr for logs, stdout for code.
        write_cmd = f"{self.python} skills/vettlab-core/generator.py --brief_path '{brief_file}' > {draft_file}"
        if not self.run_step("Editorial Writer", write_cmd): return

        # 5. QA Review
        if not self.run_step("QA Officer", f"{self.python} skills/vettlab-core/qa_officer.py --file '{draft_file}'"): return

        # 6. Publishing
        if not self.run_step("Publisher", f"{self.python} skills/vettlab-core/publisher.py --file '{draft_file}' --slug '{slug}'"): return

        print(f"\n[SUCCESS] Pipeline Completed for '{self.topic}'.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--topic", required=True)
    args = parser.parse_args()
    
    orch = TopicOrchestrator(args.topic)
    orch.start_pipeline()
