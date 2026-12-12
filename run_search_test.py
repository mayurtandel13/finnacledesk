"""Run search test and save output."""
import subprocess
import sys

result = subprocess.run(
    [sys.executable, "test_search_directly.py"],
    capture_output=True,
    text=True,
    cwd=r"c:\Users\Mayur Tandel\FinnacleDesk"
)

output = result.stdout + result.stderr

with open("search_test_results.txt", "w", encoding="utf-8") as f:
    f.write(output)
    f.write(f"\n\nExit code: {result.returncode}\n")

print(output)
print(f"\nExit code: {result.returncode}")
sys.exit(result.returncode)
