"""Run git operations and save results."""
import subprocess
import sys

LOG = "git_operations.txt"

def run_git(cmd, desc):
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(f"\n{'='*60}\n")
        f.write(f"{desc}\n")
        f.write(f"Command: {cmd}\n")
        f.write(f"{'='*60}\n")
    
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(result.stdout)
        if result.stderr:
            f.write("\nStderr:\n")
            f.write(result.stderr)
        f.write(f"\nExit code: {result.returncode}\n")
    
    print(f"{desc}: Exit code {result.returncode}")
    return result

# Clear log
with open(LOG, "w", encoding="utf-8") as f:
    f.write("Git Operations Log\n")
    f.write("="*60 + "\n")

# Stage all files
run_git("git add -A", "Stage all files")

# Check for API keys in staged files
result = run_git('git grep --cached -lE "AIza[0-9A-Za-z_-]{30}|lsv2_[a-z]{2}_"', "Check for API keys")

# Show staged files
run_git("git status --short", "Show staged files")

print(f"\nAll results saved to {LOG}")
print("Please review the log file.")
