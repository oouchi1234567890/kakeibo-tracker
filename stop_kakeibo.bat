@echo off
chcp 65001 >nul
echo Stopping Kakeibo Tracker...

powershell -NoProfile -Command "$c = Get-NetTCPConnection -LocalPort 8501 -ErrorAction SilentlyContinue; if ($c) { $c | ForEach-Object { Stop-Process -Id $_.OwningProcess -Force -ErrorAction SilentlyContinue }; Write-Host 'Kakeibo Tracker has been stopped.' } else { Write-Host 'Kakeibo Tracker is not running.' }"

pause
