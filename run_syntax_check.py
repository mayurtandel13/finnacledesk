"""Run syntax check and save output."""
import subprocess
import sys

result = subprocess.run(
    [sys.executable, "quick_syntax_check.py"],
    capture_output=True,
    text=True,
    cwd=r"c:\Users\Mayur Tandel\FinnacleDesk"
)

output = result.stdout + result.stderr

with open("syntax_check_results.txt", "w", encoding="utf-8") as f:
    f.write(output)
    f.write(f"\n\nExit code: {result.returncode}\n")

print(output)
print(f"\nExit code: {result.returncode}")
sys.exit(result.returncode)
