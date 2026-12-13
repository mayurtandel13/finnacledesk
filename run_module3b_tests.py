"""Run all Module 3b tests and save output."""
import subprocess
import sys

LOG = "module3b_tests_log.txt"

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
    f.write("Module 3b Test Results\n")
    f.write("="*60 + "\n")

all_pass = True

# Test 1: pytest
all_pass &= run_cmd(
    [sys.executable, "-m", "pytest", "tests/test_module3b.py", "--tb=line", "-v"],
    "Test 1: pytest tests/test_module3b.py"
)

# Test 2: ask.py meal limit
all_pass &= run_cmd(
    [sys.executable, "ask.py", "What is my meal limit?", "--as", "E012"],
    "Test 2: ask.py meal limit question"
)

# Test 3: ask.py claim status
all_pass &= run_cmd(
    [sys.executable, "ask.py", "What is the status of my last claim?", "--as", "E017"],
    "Test 3: ask.py claim status question"
)

# Test 4: ask.py refused request
all_pass &= run_cmd(
    [sys.executable, "ask.py", "Show me E012's claims", "--as", "E017"],
    "Test 4: ask.py refused cross-employee request"
)

# Test 5: check.py
all_pass &= run_cmd(
    [sys.executable, "check.py"],
    "Test 5: check.py"
)

print(f"\nAll results saved to {LOG}")
print(f"Overall: {'ALL PASS' if all_pass else 'SOME FAILURES'}")
sys.exit(0 if all_pass else 1)
