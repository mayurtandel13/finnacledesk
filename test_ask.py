"""Test the ask.py CLI tool."""
import subprocess
import sys
import time

# Wait a bit for rate limit
time.sleep(5)

result = subprocess.run(
    [sys.executable, "ask.py", "Hi", "--as", "E012"],
    capture_output=True,
    text=True,
    timeout=60
)

print("STDOUT:")
print(result.stdout)
print("\nSTDERR:")
print(result.stderr)
print(f"\nReturn code: {result.returncode}")

# Save to file
with open("ask_test_result.txt", "w") as f:
    f.write("STDOUT:\n")
    f.write(result.stdout)
    f.write("\n\nSTDERR:\n")
    f.write(result.stderr)
    f.write(f"\n\nReturn code: {result.returncode}\n")
