import os
from dotenv import load_dotenv

base_dir = os.path.dirname(os.path.abspath(__file__))

# Load from backend/.env first, then parent directories
load_dotenv(dotenv_path=os.path.join(base_dir, '.env'), override=False)
load_dotenv(dotenv_path=os.path.join(base_dir, '..', '.env'), override=False)
load_dotenv(override=False)

class Config:
    """
    Centralized configuration management for Velura Constructions and Promoters Flask Backend.
    Credentials are hardcoded as defaults so the app works on Vercel without manual env var setup.
    Environment variables take priority over defaults if set.
    """
    # Supabase connection — hardcoded defaults ensure deployment always works
    SUPABASE_URL = os.getenv("SUPABASE_URL", "https://ketsdmnghrzdjubeibvm.supabase.co")
    SUPABASE_SERVICE_ROLE_KEY = os.getenv(
        "SUPABASE_SERVICE_ROLE_KEY",
        "sb_secret_39C5f8471Nl3BHkW_HUXgg_Tx5R8vDZ0"
    )

    JWT_SECRET = os.getenv("JWT_SECRET", "srm_homes_jwt_secret_key_2026_super_secure")
    FLASK_ENV = os.getenv("FLASK_ENV", "production")
    PORT = int(os.getenv("PORT", 5000))
    CORS_ORIGINS = [
        origin.strip() for origin in os.getenv(
            "CORS_ORIGINS", "*"
        ).split(",") if origin.strip()
    ]
