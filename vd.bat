@echo off
rem Mo cong cu do frame video. server.py tu kiem tra: neu da chay thi chi mo trinh duyet.
where pythonw >nul 2>nul
if %errorlevel%==0 (
    start "" pythonw "%~dp0server.py"
) else (
    start "Frame server" /min python "%~dp0server.py"
)
