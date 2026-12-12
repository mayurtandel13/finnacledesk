@echo off
cd /d "c:\Users\Mayur Tandel\FinnacleDesk"
call .venv\Scripts\activate.bat
echo Testing ask.py...
python ask.py "Hi" --as E012 > final_ask.txt 2>&1
echo.
echo Testing check.py...
python check.py > final_check.txt 2>&1
echo Done. Check final_ask.txt and final_check.txt
