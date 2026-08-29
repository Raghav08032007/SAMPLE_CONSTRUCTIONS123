import sys
import os
import subprocess

# Self-healing dependency bootstrap
try:
    import flask
    import flask_cors
    import dotenv
    import supabase
except ImportError as missing_err:
    print(f"[Velura Backend System] Missing dependency detected in Python environment ({sys.executable}): {missing_err}")
    print("[Velura Backend System] Automatically installing required backend packages...")
    req_file = os.path.join(os.path.dirname(__file__), "requirements.txt")
    try:
        if os.path.exists(req_file):
            subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", req_file])
        else:
            subprocess.check_call([sys.executable, "-m", "pip", "install", "flask==3.0.3", "flask-cors==4.0.1", "python-dotenv==1.0.1", "supabase==2.7.4", "pydantic==2.8.2", "requests==2.32.3", "PyJWT==2.9.0", "Pillow==10.4.0", "email-validator==2.2.0"])
        print("[Velura Backend System] Dependencies installed successfully! Resuming server startup...")
    except Exception as install_err:
        print(f"[Velura Backend System] Package installation warning: {install_err}")
        # Try re-executing with Python 3.13 or py launcher if available
        py313 = r"C:\Users\Raghav.S\AppData\Local\Programs\Python\Python313\python.exe"
        if os.path.exists(py313) and sys.executable != py313:
            print(f"[Velura Backend System] Re-launching server using Python 3.13 ({py313})...")
            os.execv(py313, [py313, __file__] + sys.argv[1:])

from app import create_app
from config import Config

app = create_app()

if __name__ == "__main__":
    print(f"==================================================")
    print(f" Velura Constructions and Promoters Flask Backend Server")
    print(f" Running on http://localhost:{Config.PORT}")
    print(f" Environment: {Config.FLASK_ENV}")
    print(f"==================================================")
    app.run(host="0.0.0.0", port=Config.PORT, debug=(Config.FLASK_ENV == "development"), use_reloader=False)
