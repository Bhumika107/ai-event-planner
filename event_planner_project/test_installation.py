"""
Test script to verify AI Event Planner installation
"""
import sys
import os

def test_imports():
    """Test if all required modules can be imported"""
    print("🧪 Testing imports...")
    
    try:
        import google.auth
        print("✅ google.auth imported successfully")
    except ImportError as e:
        print(f"❌ Failed to import google.auth: {e}")
        return False
    
    try:
        import google_auth_oauthlib
        print("✅ google_auth_oauthlib imported successfully")
    except ImportError as e:
        print(f"❌ Failed to import google_auth_oauthlib: {e}")
        return False
    
    try:
        import googleapiclient
        print("✅ googleapiclient imported successfully")
    except ImportError as e:
        print(f"❌ Failed to import googleapiclient: {e}")
        return False
    
    try:
        import requests
        print("✅ requests imported successfully")
    except ImportError as e:
        print(f"❌ Failed to import requests: {e}")
        return False
    
    try:
        import dateutil
        print("✅ dateutil imported successfully")
    except ImportError as e:
        print(f"❌ Failed to import dateutil: {e}")
        return False
    
    try:
        import pytz
        print("✅ pytz imported successfully")
    except ImportError as e:
        print(f"❌ Failed to import pytz: {e}")
        return False
    
    return True

def test_project_structure():
    """Test if project structure is correct"""
    print("\n🧪 Testing project structure...")
    
    required_files = [
        "src/main.py",
        "src/auth.py", 
        "src/planner.py",
        "src/venue.py",
        "config/config.py",
        "requirements.txt"
    ]
    
    for file_path in required_files:
        if os.path.exists(file_path):
            print(f"✅ {file_path} exists")
        else:
            print(f"❌ {file_path} missing")
            return False
    
    return True

def test_configuration():
    """Test configuration"""
    print("\n🧪 Testing configuration...")
    
    try:
        # Add project root to path
        sys.path.append(os.path.dirname(os.path.abspath(__file__)))
        
        from config.config import Config
        print("✅ Config module imported successfully")
        
        # Test configuration validation
        is_valid = Config.validate_config()
        if is_valid:
            print("✅ Configuration validation passed")
        else:
            print("⚠️  Configuration validation failed (this is expected if API keys are not set)")
        
        return True
        
    except Exception as e:
        print(f"❌ Configuration test failed: {e}")
        return False

def test_credentials():
    """Test if credentials file exists"""
    print("\n🧪 Testing credentials...")
    
    if os.path.exists("credentials.json"):
        print("✅ credentials.json found")
        return True
    else:
        print("⚠️  credentials.json not found (this is expected for first-time setup)")
        return True  # Not a failure, just a warning

def main():
    """Main test function"""
    print("🚀 AI Event Planner Installation Test")
    print("=" * 50)
    
    all_tests_passed = True
    
    # Test imports
    if not test_imports():
        all_tests_passed = False
    
    # Test project structure
    if not test_project_structure():
        all_tests_passed = False
    
    # Test configuration
    if not test_configuration():
        all_tests_passed = False
    
    # Test credentials
    if not test_credentials():
        all_tests_passed = False
    
    print("\n" + "=" * 50)
    if all_tests_passed:
        print("🎉 All tests passed! Installation is successful.")
        print("\nNext steps:")
        print("1. Add your credentials.json file")
        print("2. Set your GOOGLE_MAPS_API_KEY environment variable")
        print("3. Run: python src/main.py")
    else:
        print("❌ Some tests failed. Please check the errors above.")
        print("Make sure you've installed all dependencies:")
        print("  pip install -r requirements.txt")

if __name__ == "__main__":
    main()
