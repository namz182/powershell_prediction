import os
import subprocess
from pathlib import Path

# PowerShell commands
commands = """
Remove-Module PSReadLine -Force -ErrorAction SilentlyContinue
Import-Module PSReadLine -RequiredVersion 2.3.6
Set-PSReadLineOption -PredictionSource History
Set-PSReadLineOption -PredictionViewStyle InlineView

# Ensure settings persist
if (!(Test-Path $PROFILE)) { New-Item -Type File -Path $PROFILE -Force }
Add-Content $PROFILE "`nRemove-Module PSReadLine -Force -ErrorAction SilentlyContinue"
Add-Content $PROFILE "`nImport-Module PSReadLine -RequiredVersion 2.3.6"
Add-Content $PROFILE "`nSet-PSReadLineOption -PredictionSource History"
Add-Content $PROFILE "`nSet-PSReadLineOption -PredictionViewStyle InlineView"
"""

# Execute in PowerShell
subprocess.run(["powershell", "-Command", commands])
print("PowerShell predictive history has been enabled successfully!")
