@echo off
cd /d "c:\Users\Mayur Tandel\FinnacleDesk"
.venv\Scripts\python.exe -m pytest tests\test_module2.py -v --tb=short
