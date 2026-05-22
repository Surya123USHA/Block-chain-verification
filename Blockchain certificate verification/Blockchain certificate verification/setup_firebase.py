"""
Firebase Setup Script for Certificate Verification System
This script initializes Firebase collections with default data
"""
from backend.firebase_config import get_db
from datetime import datetime

def setup_firebase():
    print("Firebase Setup for Certificate Verification System")
    print("-" * 60)
    
    db = get_db()
    if not db:
        print("❌ Error: Could not connect to Firebase!")
        print("\nPlease ensure:")
        print("1. You have created a Firebase project at https://console.firebase.google.com")
        print("2. You have downloaded the service account key JSON file")
        print("3. The file is saved as 'backend/firebase-credentials.json'")
        print("\nTo get your service account key:")
        print("1. Go to Firebase Console > Project Settings > Service Accounts")
        print("2. Click 'Generate New Private Key'")
        print("3. Save the downloaded file as 'firebase-credentials.json' in the backend folder")
        return
    
    try:
        # Create default users
        users_ref = db.collection('users')
        
        # Check if users already exist
        existing_users = list(users_ref.limit(1).stream())
        
        if not existing_users:
            print("\n📝 Creating default users...")
            
            # Admin user
            admin_data = {
                "username": "admin",
                "password": "admin123",
                "role": "admin",
                "created_at": datetime.now()
            }
            users_ref.add(admin_data)
            print("✅ Admin user created (username: admin, password: admin123)")
            
            # Verifier user
            verifier_data = {
                "username": "verifier",
                "password": "verify123",
                "role": "verifier",
                "created_at": datetime.now()
            }
            users_ref.add(verifier_data)
            print("✅ Verifier user created (username: verifier, password: verify123)")
        else:
            print("\n⚠️  Users already exist, skipping user creation...")
        
        # Initialize empty collections
        print("\n📝 Initializing collections...")
        
        # Ensure certificates collection exists
        certs_ref = db.collection('certificates')
        print("✅ Certificates collection ready")
        
        # Ensure merkle_roots collection exists
        merkle_ref = db.collection('merkle_roots')
        print("✅ Merkle roots collection ready")
        
        print("\n" + "=" * 60)
        print("✅ Firebase setup completed successfully!")
        print("=" * 60)
        print("\n📌 Default Login Credentials:")
        print("   Admin    - username: admin    | password: admin123")
        print("   Verifier - username: verifier | password: verify123")
        print("\n⚠️  IMPORTANT: Change these passwords in production!")
        print("\n🚀 You can now run the application with: python backend/app.py")
        
    except Exception as e:
        print(f"\n❌ Error during setup: {e}")
        print("\nPlease check your Firebase configuration and try again.")

if __name__ == "__main__":
    setup_firebase()
