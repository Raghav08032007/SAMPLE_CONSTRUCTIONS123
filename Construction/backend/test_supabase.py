import sys
sys.path.insert(0, 'e:/Construction-fixed/Construction/backend')
from app.services.supabase_service import get_supabase_admin
try:
    supabase = get_supabase_admin()
    res = supabase.table('leads').insert({
        'name': 'Test User',
        'email': 'test@example.com',
        'status': 'new'
    }).execute()
    print('SUCCESS:', res.data)
except Exception as e:
    print('ERROR:', type(e), str(e))
