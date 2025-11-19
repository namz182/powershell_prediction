@echo off
echo Installing/updating PSReadLine module...
powershell -Command "Install-Module PSReadLine -Force -Scope CurrentUser -AllowClobber -SkipPublisherCheck"
echo.
echo Enabling PowerShell predictive command history...
powershell -Command "Remove-Module PSReadLine -Force -ErrorAction SilentlyContinue"
powershell -Command "Import-Module PSReadLine -Force"
powershell -Command "Set-PSReadLineOption -PredictionSource History"
powershell -Command "Set-PSReadLineOption -PredictionViewStyle InlineView"
powershell -Command "if (!(Test-Path $PROFILE)) { New-Item -Type File -Path $PROFILE -Force }"
powershell -Command "$profileContent = Get-Content $PROFILE -ErrorAction SilentlyContinue; if ($profileContent) { $profileContent = $profileContent | Where-Object { $_ -notmatch 'PSReadLine.*RequiredVersion' }; Set-Content $PROFILE $profileContent }"
powershell -Command "Add-Content $PROFILE \"`nRemove-Module PSReadLine -Force -ErrorAction SilentlyContinue\""
powershell -Command "Add-Content $PROFILE \"`nImport-Module PSReadLine -Force\""
powershell -Command "Add-Content $PROFILE \"`nSet-PSReadLineOption -PredictionSource History\""
powershell -Command "Add-Content $PROFILE \"`nSet-PSReadLineOption -PredictionViewStyle InlineView\""
echo.
echo Done! Restart PowerShell to apply changes.
pause
