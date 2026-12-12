@echo off
cd /d "c:\Users\Mayur Tandel\FinnacleDesk"
call .venv\Scripts\activate.bat
python ask.py "Reply with just: OK" --as E012 > success_output.txt 2>&1
type success_output.txt
