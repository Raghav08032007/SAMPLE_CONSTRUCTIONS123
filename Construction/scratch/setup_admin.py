import os
import sys
from dotenv import load_dotenv
from supabase import create_client, Client

def main():
    # Load environment variables
    load_dotenv('E:/Construction-fixed/Construction/.env')
    
    url = os.environ.get("SUPABASE_URL")
    key = os.environ.get("SUPABASE_SERVICE_ROLE_KEY")
    
    if not url or not key:
        print("Missing SUPABASE_URL or SUPABASE_SERVICE_ROLE_KEY")
        sys.exit(1)
        
    supabase: Client = create_client(url, key)
    
    email = "admin@velura.com"
    password = "velura_admin_secret"
    
    # 1. Create the user in Auth
    print(f"Creating user {email}...")
    try:
        # Note: Using admin API to bypass email confirmation
        user = supabase.auth.admin.create_user({
            "email": email,
            "password": password,
            "email_confirm": True
        })
        print(f"User created with ID: {user.user.id}")
        user_id = user.user.id
    except Exception as e:
        if "already registered" in str(e).lower() or "already exists" in str(e).lower():
            print("User already exists. Attempting to fetch user ID...")
            # We can't fetch users easily by email without listing them
            users_list = supabase.auth.admin.list_users()
            user_id = None
            for u in users_list:
                if u.email == email:
                    user_id = u.id
                    break
            if not user_id:
                print("Could not find user ID.")
                sys.exit(1)
        else:
            print(f"Error creating user: {e}")
            sys.exit(1)
            
    # 2. Insert into user_roles table
    print(f"Assigning admin role to user {user_id}...")
    try:
        supabase.table("user_roles").upsert({
            "user_id": user_id,
            "role": "admin"
        }).execute()
        print("Admin role assigned successfully!")
    except Exception as e:
        print(f"Error assigning role (table might not exist yet): {e}")

if __name__ == "__main__":
    main()
