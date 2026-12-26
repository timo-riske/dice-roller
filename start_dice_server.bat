@echo off
rem Opens PowerShell in the project folder, with the server command in the clipboard (paste it, Enter)
cd /d "%~dp0"
start "" powershell -NoExit -Command "$Host.UI.RawUI.WindowTitle = 'dice-roller server 8010'; Set-Clipboard 'py dice_roller_server.py 8010'; Write-Host 'In der Zwischenablage: py dice_roller_server.py 8010'"
