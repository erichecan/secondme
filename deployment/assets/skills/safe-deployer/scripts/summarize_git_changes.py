import subprocess
import os
import re

def get_git_diff():
    try:
        # Get both staged and unstaged changes
        staged = subprocess.check_output(["git", "diff", "--cached", "--name-status"]).decode("utf-8")
        unstaged = subprocess.check_output(["git", "diff", "--name-status"]).decode("utf-8")
        return staged + unstaged
    except Exception as e:
        return f"Error getting git diff: {str(e)}"

def summarize():
    diff_status = get_git_diff()
    if not diff_status.strip():
        print("No changes detected in the workspace.")
        return

    print("### Code-Driven Change Summary ###")
    lines = diff_status.strip().split("\n")
    files_by_dir = {}
    
    for line in lines:
        parts = line.split()
        if len(parts) >= 2:
            status, path = parts[0], parts[1]
            root_dir = path.split('/')[0] if '/' in path else "root"
            if root_dir not in files_by_dir:
                files_by_dir[root_dir] = []
            files_by_dir[root_dir].append((status, path))

    for directory, files in files_by_dir.items():
        print(f"\n#### Module: {directory}")
        for status, path in files:
            print(f"- [{status}] {path}")
            # Try to get changed symbols/functions if it's a code file
            if path.endswith(('.py', '.js', '.jsx', '.ts', '.tsx')):
                try:
                    # Get lines starting with @@ (diff hunks)
                    hunks = subprocess.check_output(["git", "diff", "HEAD", "--", path]).decode("utf-8")
                    functions = re.findall(r"@@.*@@\s*(.*)", hunks)
                    if functions:
                        # Clean up and filter out common noise
                        clean_funcs = set([f.strip() for f in functions if f.strip() and not f.strip().startswith(('class', 'import', 'from'))])
                        if clean_funcs:
                            print(f"  * Affected areas: {', '.join(list(clean_funcs)[:5])}")
                except:
                    pass

if __name__ == "__main__":
    summarize()
