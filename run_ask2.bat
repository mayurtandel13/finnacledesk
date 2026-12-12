@echo off
cd /d "c:\Users\Mayur Tandel\FinnacleDesk"
call .venv\Scripts\activate.bat
python ask.py "Hello" --as E012 > ask_output2.txt 2>&1
type ask_output2.txt
