from supabase import create_client, Client, ClientOptions
from config import Config

_supabase_admin_client: Client = None

def is_valid_supabase_key(key: str) -> bool:
    """
    Validates a Supabase service role key.
    Supabase keys can be in two formats:
    - New format: sb_secret_<token> or sb_publishable_<token>  (valid)
    - Legacy JWT format: eyJ...  (valid)
    Rejects empty, None, or clearly placeholder/too-short values.
    """
    if not key or not isinstance(key, str):
        return False
    key = key.strip()
    if len(key) < 20:
        return False
    # Accept new Supabase sb_secret_ and sb_publishable_ key formats
    if key.startswith("sb_secret_") or key.startswith("sb_publishable_"):
        return len(key) > 20  # Must be more than just the prefix
    # Accept legacy Supabase JWT tokens
    return key.count(".") == 2 or key.startswith("eyJ")

def get_supabase_admin() -> Client:
    global _supabase_admin_client
    if _supabase_admin_client is None:
        if not Config.SUPABASE_URL or not is_valid_supabase_key(Config.SUPABASE_SERVICE_ROLE_KEY):
            raise ValueError("SUPABASE_URL and a valid SUPABASE_SERVICE_ROLE_KEY JWT token must be configured.")
        headers = {
            "apikey": Config.SUPABASE_SERVICE_ROLE_KEY,
            "Authorization": f"Bearer {Config.SUPABASE_SERVICE_ROLE_KEY}"
        }
        opts = ClientOptions(headers=headers)
        _supabase_admin_client = create_client(Config.SUPABASE_URL, Config.SUPABASE_SERVICE_ROLE_KEY, options=opts)
    return _supabase_admin_client


