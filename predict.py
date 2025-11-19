import os
import subprocess
from pathlib import Path

print("Installing/updating PSReadLine module...")

# First, install or update PSReadLine to get version 2.3.6 or newer
install_commands = """
Install-Module PSReadLine -Force -Scope CurrentUser -AllowClobber -SkipPublisherCheck
"""

result = subprocess.run(["powershell", "-Command", install_commands], capture_output=True, text=True)
if result.returncode != 0:
    print(f"Warning during installation: {result.stderr}")
    print("Attempting to continue anyway...\n")

print("Configuring PowerShell prediction settings...")

# PowerShell commands to configure predictions
commands = """
Remove-Module PSReadLine -Force -ErrorAction SilentlyContinue
Import-Module PSReadLine -Force
Set-PSReadLineOption -PredictionSource History
Set-PSReadLineOption -PredictionViewStyle InlineView

# Ensure settings persist
if (!(Test-Path $PROFILE)) { New-Item -Type File -Path $PROFILE -Force }

# Remove old entries if they exist
$profileContent = Get-Content $PROFILE -ErrorAction SilentlyContinue
if ($profileContent) {
    $profileContent = $profileContent | Where-Object { $_ -notmatch 'PSReadLine.*RequiredVersion' }
    Set-Content $PROFILE $profileContent
}

# Add new configuration
Add-Content $PROFILE "`nRemove-Module PSReadLine -Force -ErrorAction SilentlyContinue"
Add-Content $PROFILE "`nImport-Module PSReadLine -Force"
Add-Content $PROFILE "`nSet-PSReadLineOption -PredictionSource History"
Add-Content $PROFILE "`nSet-PSReadLineOption -PredictionViewStyle InlineView"
"""

# Execute in PowerShell
result = subprocess.run(["powershell", "-Command", commands], capture_output=True, text=True)
if result.returncode == 0:
    print("\n✓ PowerShell predictive history has been enabled successfully!")
    print("\nPlease restart PowerShell for the changes to take full effect.")
else:
    print(f"\nError occurred:\n{result.stderr}")
    print("\nPlease check the README for manual installation steps.")
