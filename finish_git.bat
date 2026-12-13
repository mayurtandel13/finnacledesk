@echo off
cd /d "c:\Users\Mayur Tandel\FinnacleDesk"

echo Staging all files...
git add -A
echo.

echo Checking for API keys...
git grep --cached -lE "AIza[0-9A-Za-z_-]{30}|lsv2_[a-z]{2}_"
if %ERRORLEVEL% NEQ 0 (
    echo No API keys found - Good!
)
echo.

echo Staged files:
git status --short
echo.

echo Ready to commit. Run: git commit -m "Module 3b: the guard and the agent"
pause
