"""Run ask.py with meal limit question."""
import subprocess
import sys

result = subprocess.run(
    [sys.executable, "ask.py", "What is my meal limit?", "--as", "E012"],
    capture_output=True,
    text=True,
    cwd=r"c:\Users\Mayur Tandel\FinnacleDesk"
)

output = result.stdout + result.stderr

with open("ask1_results.txt", "w", encoding="utf-8") as f:
    f.write(output)
    f.write(f"\n\nExit code: {result.returncode}\n")

print(output)
print(f"\nExit code: {result.returncode}")
sys.exit(result.returncode)
