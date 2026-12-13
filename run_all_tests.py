"""Run all Module 3a tests and save output."""
import subprocess
import sys

LOG = "all_tests_log.txt"

def run_cmd(cmd, desc):
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(f"\n{'='*60}\n")
        f.write(f"{desc}\n")
        f.write(f"Command: {' '.join(cmd)}\n")
        f.write(f"{'='*60}\n")
    
    result = subprocess.run(cmd, capture_output=True, text=True)
    
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(result.stdout)
        if result.stderr:
            f.write("\nStderr:\n")
            f.write(result.stderr)
        f.write(f"\nExit code: {result.returncode}\n")
    
    print(f"{desc}: {'PASS' if result.returncode == 0 else 'FAIL'}")
    return result.returncode == 0

# Clear log
with open(LOG, "w", encoding="utf-8") as f:
    f.write("Module 3a Test Results\n")
    f.write("="*60 + "\n")

all_pass = True

# Test 1: pytest
all_pass &= run_cmd(
    [sys.executable, "-m", "pytest", "tests/test_module3a.py", "--tb=line", "-q"],
    "Test 1: pytest tests/test_module3a.py"
)

# Test 2: tools_check E017
all_pass &= run_cmd(
    [sys.executable, "tools_check.py", "--as", "E017"],
    "Test 2: tools_check.py --as E017"
)

# Test 3: tools_check E012
all_pass &= run_cmd(
    [sys.executable, "tools_check.py", "--as", "E012"],
    "Test 3: tools_check.py --as E012"
)

# Test 4: check.py
all_pass &= run_cmd(
    [sys.executable, "check.py"],
    "Test 4: check.py"
)

print(f"\nAll results saved to {LOG}")
print(f"Overall: {'ALL PASS' if all_pass else 'SOME FAILURES'}")
sys.exit(0 if all_pass else 1)
