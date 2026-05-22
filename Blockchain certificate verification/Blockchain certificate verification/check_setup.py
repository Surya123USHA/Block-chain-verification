"""
Setup Verification Script
Run this to check if your environment is properly configured
"""
import sys
import os

def check_python_version():
    """Check if Python version is 3.8 or higher"""
    version = sys.version_info
    if version.major >= 3 and version.minor >= 8:
        print(f"✅ Python version: {version.major}.{version.minor}.{version.micro}")
        return True
    else:
        print(f"❌ Python version: {version.major}.{version.minor}.{version.micro}")
        print("   Required: Python 3.8 or higher")
        return False

def check_dependencies():
    """Check if required packages are installed"""
    required_packages = {
        'flask': 'Flask',
        'firebase_admin': 'firebase-admin',
        'qrcode': 'qrcode',
        'PIL': 'Pillow',
        'cv2': 'opencv-python',
        'pyzbar': 'pyzbar'
    }
    
    all_installed = True
    print("\n📦 Checking dependencies:")
    
    for module, package in required_packages.items():
        try:
            __import__(module)
            print(f"✅ {package}")
        except ImportError:
            print(f"❌ {package} - Not installed")
            all_installed = False
    
    if not all_installed:
        print("\n💡 Install missing packages with: pip install -r requirements.txt")
    
    return all_installed

def check_firebase_credentials():
    """Check if Firebase credentials file exists"""
    cred_path = os.path.join('backend', 'firebase-credentials.json')
    
    if os.path.exists(cred_path):
        print(f"\n✅ Firebase credentials found at: {cred_path}")
        return True
    else:
        print(f"\n❌ Firebase credentials not found!")
        print(f"   Expected location: {cred_path}")
        print("\n💡 To fix this:")
        print("   1. Go to Firebase Console (https://console.firebase.google.com)")
        print("   2. Select your project")
        print("   3. Go to Project Settings > Service Accounts")
        print("   4. Click 'Generate New Private Key'")
        print(f"   5. Save the downloaded file as: {cred_path}")
        return False

def check_directory_structure():
    """Check if required directories exist"""
    required_dirs = [
        'backend',
        'backend/static',
        'backend/static/css',
        'backend/static/js',
        'backend/static/qrcodes',
        'backend/templates',
        'backend/uploads'
    ]
    
    print("\n📁 Checking directory structure:")
    all_exist = True
    
    for directory in required_dirs:
        if os.path.exists(directory):
            print(f"✅ {directory}")
        else:
            print(f"❌ {directory} - Missing")
            all_exist = False
    
    return all_exist

def check_required_files():
    """Check if required files exist"""
    required_files = [
        'backend/app.py',
        'backend/config.py',
        'backend/firebase_config.py',
        'backend/merkle_tree.py',
        'backend/qr_decoder.py',
        'setup_firebase.py',
        'requirements.txt'
    ]
    
    print("\n📄 Checking required files:")
    all_exist = True
    
    for file in required_files:
        if os.path.exists(file):
            print(f"✅ {file}")
        else:
            print(f"❌ {file} - Missing")
            all_exist = False
    
    return all_exist

def test_firebase_connection():
    """Test Firebase connection"""
    print("\n🔥 Testing Firebase connection:")
    
    try:
        from backend.firebase_config import get_db
        db = get_db()
        
        if db:
            print("✅ Firebase connection successful!")
            
            # Try to access collections
            try:
                users_ref = db.collection('users')
                print("✅ Can access Firestore collections")
                return True
            except Exception as e:
                print(f"⚠️  Connected but cannot access collections: {e}")
                return False
        else:
            print("❌ Firebase connection failed")
            print("   Make sure firebase-credentials.json is valid")
            return False
            
    except Exception as e:
        print(f"❌ Error testing Firebase: {e}")
        return False

def main():
    """Run all checks"""
    print("=" * 60)
    print("Certificate Verification System - Setup Check")
    print("=" * 60)
    
    checks = {
        "Python Version": check_python_version(),
        "Dependencies": check_dependencies(),
        "Firebase Credentials": check_firebase_credentials(),
        "Directory Structure": check_directory_structure(),
        "Required Files": check_required_files()
    }
    
    # Only test Firebase if credentials exist
    if checks["Firebase Credentials"]:
        checks["Firebase Connection"] = test_firebase_connection()
    
    # Summary
    print("\n" + "=" * 60)
    print("SUMMARY")
    print("=" * 60)
    
    passed = sum(1 for v in checks.values() if v)
    total = len(checks)
    
    for check, result in checks.items():
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status} - {check}")
    
    print("\n" + "=" * 60)
    
    if passed == total:
        print("🎉 All checks passed! You're ready to go!")
        print("\nNext steps:")
        print("1. Run: python setup_firebase.py")
        print("2. Run: cd backend && python app.py")
        print("3. Open: http://localhost:5000")
    else:
        print(f"⚠️  {total - passed} check(s) failed. Please fix the issues above.")
        print("\n💡 Quick fixes:")
        print("- Install dependencies: pip install -r requirements.txt")
        print("- Set up Firebase: See FIREBASE_SETUP_GUIDE.md")
        print("- Check file structure: Ensure all files are in place")
    
    print("=" * 60)

if __name__ == "__main__":
    main()
