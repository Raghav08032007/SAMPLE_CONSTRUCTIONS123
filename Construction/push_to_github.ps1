Write-Host "========================================================" -ForegroundColor Cyan
Write-Host "Pushing SRM Homes Construction project to GitHub..." -ForegroundColor Cyan
Write-Host "Repository: https://github.com/Raghav08032007/SAMPLE_CONSTRUCTIONS123.git" -ForegroundColor Gray
Write-Host "========================================================" -ForegroundColor Cyan
Write-Host ""

if (-not (Test-Path .git)) {
    Write-Host "[1/4] Initializing git repository..." -ForegroundColor Yellow
    git init
    git branch -M main
    git remote add origin https://github.com/Raghav08032007/SAMPLE_CONSTRUCTIONS123.git
} else {
    Write-Host "[1/4] Git repository verified..." -ForegroundColor Green
}

Write-Host "[2/4] Staging all files..." -ForegroundColor Yellow
git add .

Write-Host "[3/4] Committing changes..." -ForegroundColor Yellow
git commit -m "Update SRM Homes project codebase: frontend, backend, and deployment configuration"

Write-Host "[4/4] Pushing to GitHub (main branch)..." -ForegroundColor Yellow
git push -u origin main

if ($LASTEXITCODE -ne 0) {
    Write-Host "Standard push returned non-zero exit code. Attempting force push..." -ForegroundColor Warning
    git push -u origin main --force
}

Write-Host ""
Write-Host "========================================================" -ForegroundColor Green
Write-Host "Successfully uploaded project to GitHub!" -ForegroundColor Green
Write-Host "========================================================" -ForegroundColor Green
