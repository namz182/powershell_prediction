# PowerShell Prediction - Manual Setup

This repository contains a tiny utility to enable PowerShell command prediction using the PSReadLine module (version 2.3.6)

This README documents the manual steps to perform the same actions as the included scripts (`predict.bat` and `predict.py`). Follow these instructions if you prefer to run commands by hand, or to understand what the scripts do.

## What this does (short)

- Unloads any existing PSReadLine module from the current session.
- Imports PSReadLine version 2.3.6.
- Enables history-based inline command prediction.
- Persists the above settings into your PowerShell profile so they apply automatically for future sessions.

> Tested on Windows with PowerShell (Windows PowerShell / PowerShell Core). Use an elevated shell only if you see permission errors when editing your profile.

## Manual step-by-step (PowerShell)

Open Windows PowerShell and run the following commands one by one.

### Step 0: Install or update PSReadLine (required)

The prediction features require PSReadLine version 2.3.6 or newer. First, install or update the module:

```powershell
Install-Module PSReadLine -Force -Scope CurrentUser -AllowClobber -SkipPublisherCheck
```

This will download and install the latest version from the PowerShell Gallery. If prompted, confirm the installation.

### Step 1: Configure the current session

1) Unload any currently loaded PSReadLine module:

```powershell
Remove-Module PSReadLine -Force -ErrorAction SilentlyContinue
```

2) Import the PSReadLine module (now using the updated version):

```powershell
Import-Module PSReadLine -Force
```

3) Enable history-based inline predictions and set the view style:

```powershell
Set-PSReadLineOption -PredictionSource History
Set-PSReadLineOption -PredictionViewStyle InlineView
```

4) Persist the settings so they run on every new PowerShell session. This adds the same commands to your PowerShell profile file (`$PROFILE`). If the file doesn't exist it will be created.

```powershell
if (!(Test-Path $PROFILE)) { New-Item -Type File -Path $PROFILE -Force }

# Remove old version-specific entries if they exist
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
```

After running the commands above, close and re-open PowerShell to load the profile changes.

## Quick verification

Run:

```powershell
Get-Module PSReadLine
```

You should see something like:

```
ModuleType Version    Name
---------- -------    ----
Script     2.3.6      PSReadLine
```

(or a newer version like 2.4.0 or higher)

Try typing a previously used multi-word command; PowerShell should show inline suggestions based on your command history.

## If something goes wrong

- **"The specified module 'PSReadLine' with version 'X.X.X' was not loaded"**: This means you need to install or update PSReadLine first. Run:

```powershell
Install-Module PSReadLine -Force -Scope CurrentUser -AllowClobber -SkipPublisherCheck
```

- **"A parameter cannot be found that matches parameter name 'PredictionSource'"**: Your PSReadLine version is too old (< 2.1.0). Update it:

```powershell
Update-Module PSReadLine -Force
```

- If you can't modify `$PROFILE` due to permissions, run PowerShell as Administrator or use `-Scope CurrentUser` when installing modules.

- To remove the persistent changes later, edit the file at the path in `$PROFILE` and delete the lines that were added.

## Files in this repo

- `predict.bat` — batch file that runs the same PowerShell commands from a Windows command prompt.
- `predict.py` — a Python helper that runs the PowerShell commands programmatically.

## Notes

- The inline prediction feature requires a recent PSReadLine version. Version 2.3.6 is used here because it exposes `PredictionSource` and `PredictionViewStyle` options reliably across PowerShell versions.

