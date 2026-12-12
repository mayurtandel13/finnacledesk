@echo off
cd /d "c:\Users\Mayur Tandel\FinnacleDesk"
call .venv\Scripts\activate.bat
python ask.py "What is FinnacleDesk?" --as E012 > ask_output.txt 2>&1
type ask_output.txt
