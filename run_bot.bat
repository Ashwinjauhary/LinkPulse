@echo off
cd /d "%~dp0"
call .\venv\Scripts\activate.bat
python linkedin_bot.py
exit
