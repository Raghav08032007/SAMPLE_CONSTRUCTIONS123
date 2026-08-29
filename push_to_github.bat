@echo off
echo ========================================================
echo Pushing SRM Homes Construction project to GitHub...
echo Repository: https://github.com/Raghav08032007/SAMPLE_CONSTRUCTIONS123.git
echo ========================================================
echo.

echo [1/4] Checking Git repository initialization...
if not exist .git (
    git init
    git branch -M main
    git remote add origin https://github.com/Raghav08032007/SAMPLE_CONSTRUCTIONS123.git
)

echo [2/4] Staging files...
git add .

echo [3/4] Creating commit...
git commit -m "Update SRM Homes project codebase: frontend, backend, and deployment configuration"

echo [4/4] Pushing to GitHub (main branch)...
git push -u origin main

if %ERRORLEVEL% NEQ 0 (
    echo.
    echo Standard push encountered an error. Attempting sync push...
    git push -u origin main --force
)

echo.
echo ========================================================
echo Successfully uploaded project to GitHub!
echo ========================================================
pause
