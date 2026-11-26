$ErrorActionPreference = 'Stop'
Set-Location -LiteralPath $PSScriptRoot
function Check-Exit { if ($LASTEXITCODE -ne 0) { throw "Setup command failed with exit code $LASTEXITCODE" } }
if (!(Test-Path -LiteralPath 'backend/.venv/Scripts/python.exe')) {
    py -3 -m venv backend/.venv
    Check-Exit
}
& backend/.venv/Scripts/python.exe -m pip install -r backend/requirements.lock
Check-Exit
Push-Location frontend
try { npm.cmd ci; Check-Exit } finally { Pop-Location }
$env:LMS_ENV = 'development'
$env:POSTGRES_DB = ''
$env:PUBLIC_APP_URL = 'http://127.0.0.1:3100'
& backend/.venv/Scripts/python.exe backend/manage.py migrate --noinput
Check-Exit
if (!(Test-Path -LiteralPath 'backend/.env')) { Copy-Item -LiteralPath 'backend/.env.example' -Destination 'backend/.env' }
Write-Host 'Setup complete. Existing accounts and learning data were preserved.'
Write-Host 'For a fresh local installation, create your own account with:'
Write-Host 'backend/.venv/Scripts/python.exe backend/manage.py create_local_account'
Write-Host 'Set Gemini values in backend/.env to enable real AI answers.'
Write-Host 'Open this folder in VS Code and run task Admiezo: Run all.'
Write-Host 'Open http://127.0.0.1:3100/lms/home'
