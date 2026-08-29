@echo off
echo Starting Velura Constructions and Promoters Flask Backend using Virtual Environment...
if exist "venv\Scripts\python.exe" (
    venv\Scripts\python.exe run.py
) else (
    pip install -r requirements.txt
    python run.py
)
