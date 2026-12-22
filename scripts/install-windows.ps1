<#
.SYNOPSIS
    Installs VS Code, Claude Code (CLI) and the Claude Code VS Code extension on Windows.
.DESCRIPTION
    Uses winget, so nothing is piped from the internet into a shell.
    Run in a normal (not Administrator) PowerShell:
        powershell -ExecutionPolicy Bypass -File .\scripts\install-windows.ps1
    Safe to re-run: items that are already installed are skipped.
#>
$ErrorActionPreference = 'Stop'

function Update-SessionPath {
    $machine = [Environment]::GetEnvironmentVariable('Path', 'Machine')
    $user    = [Environment]::GetEnvironmentVariable('Path', 'User')
    $env:Path = "$machine;$user"
}

function Install-WingetPackage {
    param([string]$Id, [string]$Name)
    winget list --id $Id --exact --accept-source-agreements *> $null
    if ($LASTEXITCODE -eq 0) {
        Write-Host "[skip] $Name is already installed."
        return
    }
    Write-Host "[install] $Name ($Id)"
    winget install --id $Id --exact --silent `
        --accept-package-agreements --accept-source-agreements
    if ($LASTEXITCODE -ne 0) { throw "winget failed to install $Name (exit $LASTEXITCODE)." }
}

if (-not (Get-Command winget -ErrorAction SilentlyContinue)) {
    throw 'winget not found. Update "App Installer" from the Microsoft Store, then re-run.'
}

# 1. Git for Windows: Claude Code uses Git Bash when it is present.
Install-WingetPackage -Id 'Git.Git' -Name 'Git for Windows'

# 2. VS Code
Install-WingetPackage -Id 'Microsoft.VisualStudioCode' -Name 'Visual Studio Code'

# 3. Claude Code CLI
Install-WingetPackage -Id 'Anthropic.ClaudeCode' -Name 'Claude Code'

Update-SessionPath

# 4. Claude Code extension for VS Code
$code = Get-Command code -ErrorAction SilentlyContinue
if (-not $code) {
    $fallback = Join-Path $env:LOCALAPPDATA 'Programs\Microsoft VS Code\bin\code.cmd'
    if (Test-Path $fallback) { $code = $fallback }
}
if (-not $code) { throw 'VS Code installed, but the "code" command was not found. Reopen PowerShell and re-run.' }

Write-Host '[install] VS Code extension anthropic.claude-code'
& $code --install-extension anthropic.claude-code --force
if ($LASTEXITCODE -ne 0) { throw 'Extension install failed.' }

# 5. Check
Write-Host "`nInstalled:"
& $code --list-extensions --show-versions | Select-String 'anthropic.claude-code'
foreach ($tool in 'git', 'claude') {
    $cmd = Get-Command $tool -ErrorAction SilentlyContinue
    if ($cmd) { Write-Host ("{0}: {1}" -f $tool, (& $tool --version)) }
    else      { Write-Host "$tool: not on PATH yet. Close and reopen PowerShell." }
}

Write-Host "`nDone. Close and reopen VS Code and PowerShell, then run: claude"
Write-Host 'You need a paid Claude plan or a Console account to sign in.'
