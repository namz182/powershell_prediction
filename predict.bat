@echo off
echo Enabling PowerShell predictive command history...
powershell -Command "Remove-Module PSReadLine -Force -ErrorAction SilentlyContinue"
powershell -Command "Import-Module PSReadLine -RequiredVersion 2.3.6"
powershell -Command "Set-PSReadLineOption -PredictionSource History"
powershell -Command "Set-PSReadLineOption -PredictionViewStyle InlineView"
powershell -Command "if (!(Test-Path $PROFILE)) { New-Item -Type File -Path $PROFILE -Force }"
powershell -Command "Add-Content $PROFILE \"`nRemove-Module PSReadLine -Force -ErrorAction SilentlyContinue\""
powershell -Command "Add-Content $PROFILE \"`nImport-Module PSReadLine -RequiredVersion 2.3.6\""
powershell -Command "Add-Content $PROFILE \"`nSet-PSReadLineOption -PredictionSource History\""
powershell -Command "Add-Content $PROFILE \"`nSet-PSReadLineOption -PredictionViewStyle InlineView\""
echo Done! Restart PowerShell to apply changes.
pause
