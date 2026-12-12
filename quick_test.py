"""Quick test to verify the implementation works."""
import sys
sys.path.insert(0, ".")

# Run the tests
import subprocess
result = subprocess.run(
    [sys.executable, "-m", "pytest", "tests/test_module1.py", "-v", "--tb=short"],
    capture_output=True,
    text=True
)

print(result.stdout)
print(result.stderr)
sys.exit(result.returncode)
