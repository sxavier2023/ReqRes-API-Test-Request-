@echo off
cd /d "%~dp0"

echo Initializing Git repository...
git init

echo Adding remote origin...
git remote add origin https://github.com/sxavier2023/ReqResLoginAPI.git 2>nul

echo Renaming branch to main...
git branch -M main

echo Adding all files...
git add .

echo Committing...
git commit -m "Initial commit"

echo Pushing to main branch...
git push -u origin main

pause
