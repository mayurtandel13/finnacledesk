import subprocess
import os

os.chdir(r'c:\Users\Mayur Tandel\FinnacleDesk')

print("Adding all files...")
result = subprocess.run(['git', 'add', '-A'], capture_output=True, text=True)
print(f"git add exit code: {result.returncode}")
if result.stdout:
    print(f"stdout: {result.stdout}")
if result.stderr:
    print(f"stderr: {result.stderr}")

print("\nChecking for API keys...")
result = subprocess.run(['git', 'grep', '--cached', '-lE', r'AIza[0-9A-Za-z_-]{30}|lsv2_[a-z]{2}_'], 
                       capture_output=True, text=True)
print(f"Key check exit code: {result.returncode}")
if result.stdout:
    print(f"Found files with keys:\n{result.stdout}")
else:
    print("No files with API keys found (good!)")

print("\nShowing staged files...")
result = subprocess.run(['git', 'status', '--short'], capture_output=True, text=True)
print(result.stdout)
