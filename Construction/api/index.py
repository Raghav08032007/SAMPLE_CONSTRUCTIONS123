import sys
import os

# Add the backend directory to sys.path so app and config can be imported by Flask
backend_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'backend'))
root_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))

if backend_dir not in sys.path:
    sys.path.insert(0, backend_dir)

# Load environment variables from .env files before creating the app
# This ensures Supabase credentials are available on Vercel
try:
    from dotenv import load_dotenv
    load_dotenv(dotenv_path=os.path.join(root_dir, '.env'), override=False)
    load_dotenv(dotenv_path=os.path.join(backend_dir, '.env'), override=False)
except Exception:
    pass

from app import create_app

app = create_app()
