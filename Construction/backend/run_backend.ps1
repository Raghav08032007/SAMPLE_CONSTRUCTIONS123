Write-Host "Starting SRM Homes Flask Backend using Virtual Environment..." -ForegroundColor Green
if (Test-Path ".\venv\Scripts\python.exe") {
    & ".\venv\Scripts\python.exe" run.py
} else {
    pip install -r requirements.txt
    python run.py
}
