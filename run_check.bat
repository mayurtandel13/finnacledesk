@echo off
cd /d "c:\Users\Mayur Tandel\FinnacleDesk"
call .venv\Scripts\activate.bat
python check.py > check_output.txt 2>&1
type check_output.txt
