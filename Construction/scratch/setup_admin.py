import os
import sys
from dotenv import load_dotenv
from supabase import create_client, Client

def main():
    load_dotenv('E:/Construction-fixed/Construction/.env')
    
    url = os.environ.get("SUPABASE_URL")
    key = os.environ.get("SUPABASE_SERVICE_ROLE_KEY")
    
    if not url or not key:
        print("Missing SUPABASE_URL or SUPABASE_SERVICE_ROLE_KEY")
        sys.exit(1)
        
    supabase: Client = create_client(url, key)
    
    email = "admin@velura.com"
    password = "SRMHomes2026Admin!"
    
    print(f"Ensuring user {email} exists with password '{password}'...")
    
    # 1. Fetch user if exists
    users_list = supabase.auth.admin.list_users()
    user_id = None
    for u in users_list:
        if u.email == email:
            user_id = u.id
            break
            
    if user_id:
        print(f"Updating password for existing user ID: {user_id}...")
        supabase.auth.admin.update_user_by_id(user_id, {
            "password": password,
            "email_confirm": True
        })
        print("Password updated successfully!")
    else:
        print(f"Creating user {email}...")
        user = supabase.auth.admin.create_user({
            "email": email,
            "password": password,
            "email_confirm": True
        })
        user_id = user.user.id
        print(f"User created with ID: {user_id}")
        
    # 2. Insert into user_roles table
    print(f"Assigning admin role to user {user_id}...")
    try:
        supabase.table("user_roles").upsert({
            "user_id": user_id,
            "role": "admin"
        }).execute()
        print("Admin role assigned successfully!")
    except Exception as e:
        print(f"Note on user_roles: {e}")

if __name__ == "__main__":
    main()
