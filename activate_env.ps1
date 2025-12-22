# Alternative activation script for restricted execution policies
# Usage: powershell -ExecutionPolicy Bypass -File activate_env.ps1

Write-Host "Python Virtual Environment Activation" -ForegroundColor Green
Write-Host "======================================" -ForegroundColor Cyan

if (Test-Path "venv\Scripts\Activate.ps1") {
    & "venv\Scripts\Activate.ps1"
    Write-Host "`nVirtual environment activated!" -ForegroundColor Green
    Write-Host "Python: " -NoNewline -ForegroundColor Cyan
    & python --version
    Write-Host "`nTo deactivate, type: deactivate" -ForegroundColor Yellow
} else {
    Write-Host "Error: Virtual environment not found." -ForegroundColor Red
    Write-Host "Please run setup_env.ps1 first to create the environment." -ForegroundColor Yellow
}
