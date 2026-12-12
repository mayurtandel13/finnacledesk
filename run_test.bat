@echo off
cd /d "c:\Users\Mayur Tandel\FinnacleDesk"
call .venv\Scripts\activate.bat
python -m pytest tests/test_module1.py -v --tb=short > test_output.txt 2>&1
type test_output.txt
