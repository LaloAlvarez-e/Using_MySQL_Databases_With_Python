# PowerShell script to create Python virtual environment
# Usage: .\setup_env.ps1

Write-Host "Creating Python virtual environment..." -ForegroundColor Green

# Check if Python is installed
try {
    $pythonVersion = python --version
    Write-Host "Found: $pythonVersion" -ForegroundColor Cyan
} catch {
    Write-Host "Error: Python is not installed or not in PATH" -ForegroundColor Red
    exit 1
}

# Create virtual environment
if (Test-Path "venv") {
    Write-Host "Virtual environment 'venv' already exists." -ForegroundColor Yellow
    $response = Read-Host "Do you want to recreate it? (y/n)"
    if ($response -eq 'y') {
        Write-Host "Removing existing virtual environment..." -ForegroundColor Yellow
        Remove-Item -Recurse -Force venv
        python -m venv venv
        Write-Host "Virtual environment recreated successfully!" -ForegroundColor Green
    }
} else {
    python -m venv venv
    Write-Host "Virtual environment created successfully!" -ForegroundColor Green
}

# Activate virtual environment
Write-Host "`nActivating virtual environment..." -ForegroundColor Green
& "venv\Scripts\Activate.ps1"

# Upgrade pip, setuptools, and wheel
Write-Host "`nUpgrading pip, setuptools, and wheel..." -ForegroundColor Green
python -m pip install --upgrade pip setuptools wheel

# Install requirements
if (Test-Path "requirements.txt") {
    Write-Host "`nInstalling packages from requirements.txt..." -ForegroundColor Green
    Write-Host "This may take a few minutes..." -ForegroundColor Cyan
    pip install -r requirements.txt --prefer-binary
    if ($LASTEXITCODE -eq 0) {
        Write-Host "`nPackages installed successfully!" -ForegroundColor Green
    } else {
        Write-Host "`nError: Some packages failed to install. Check the error messages above." -ForegroundColor Red
    }
} else {
    Write-Host "`nWarning: requirements.txt not found. Skipping package installation." -ForegroundColor Yellow
}

Write-Host "`n========================================" -ForegroundColor Cyan
Write-Host "Setup complete!" -ForegroundColor Green
Write-Host "To activate the environment, run:" -ForegroundColor Cyan
Write-Host "  venv\Scripts\Activate.ps1" -ForegroundColor Yellow
Write-Host "To deactivate, run:" -ForegroundColor Cyan
Write-Host "  deactivate" -ForegroundColor Yellow
Write-Host "========================================`n" -ForegroundColor Cyan
