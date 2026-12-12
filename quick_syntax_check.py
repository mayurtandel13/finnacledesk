"""Quick syntax check for the implemented functions."""
import py_compile
import sys

files_to_check = [
    r"c:\Users\Mayur Tandel\FinnacleDesk\build_index.py",
    r"c:\Users\Mayur Tandel\FinnacleDesk\handbook_search.py"
]

print("=" * 60)
print("Syntax Check")
print("=" * 60)

all_ok = True
for filepath in files_to_check:
    try:
        py_compile.compile(filepath, doraise=True)
        print(f"PASS: {filepath.split('\\')[-1]} - Syntax OK")
    except py_compile.PyCompileError as e:
        print(f"FAIL: {filepath.split('\\')[-1]} - Syntax Error:")
        print(f"  {e}")
        all_ok = False

print("=" * 60)
if all_ok:
    print("All files have valid Python syntax!")
    sys.exit(0)
else:
    print("Some files have syntax errors!")
    sys.exit(1)
