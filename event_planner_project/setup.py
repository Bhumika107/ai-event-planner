"""
Setup script for AI Event Planner
"""
import os
import sys
import subprocess
from pathlib import Path


def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 7):
        print("❌ Python 3.7 or higher is required.")
        print(f"Current version: {sys.version}")
        return False
    print(f"✅ Python version: {sys.version.split()[0]}")
    return True


def create_virtual_environment():
    """Create virtual environment"""
    try:
        print("🔧 Creating virtual environment...")
        subprocess.run([sys.executable, "-m", "venv", "venv"], check=True)
        print("✅ Virtual environment created successfully!")
        return True
    except subprocess.CalledProcessError:
        print("❌ Failed to create virtual environment.")
        return False


def install_dependencies():
    """Install required dependencies"""
    try:
        print("📦 Installing dependencies...")
        
        # Determine the correct pip path based on OS
        if os.name == 'nt':  # Windows
            pip_path = os.path.join("venv", "Scripts", "pip")
        else:  # macOS/Linux
            pip_path = os.path.join("venv", "bin", "pip")
        
        subprocess.run([pip_path, "install", "-r", "requirements.txt"], check=True)
        print("✅ Dependencies installed successfully!")
        return True
    except subprocess.CalledProcessError:
        print("❌ Failed to install dependencies.")
        return False


def check_credentials():
    """Check if credentials.json exists"""
    if os.path.exists("credentials.json"):
        print("✅ credentials.json found!")
        return True
    else:
        print("⚠️  credentials.json not found.")
        print("Please download your OAuth 2.0 credentials from Google Cloud Console")
        print("and save them as 'credentials.json' in the project root.")
        return False


def check_api_key():
    """Check if Google Maps API key is set"""
    api_key = os.getenv('GOOGLE_MAPS_API_KEY')
    if api_key:
        print("✅ Google Maps API key is set!")
        return True
    else:
        print("⚠️  GOOGLE_MAPS_API_KEY environment variable not set.")
        print("Please set your Google Maps API key:")
        if os.name == 'nt':  # Windows
            print("  PowerShell: $env:GOOGLE_MAPS_API_KEY=\"your_api_key_here\"")
            print("  Command Prompt: set GOOGLE_MAPS_API_KEY=your_api_key_here")
        else:  # macOS/Linux
            print("  export GOOGLE_MAPS_API_KEY=\"your_api_key_here\"")
        return False


def main():
    """Main setup function"""
    print("🚀 AI Event Planner Setup")
    print("=" * 40)
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Create virtual environment
    if not create_virtual_environment():
        sys.exit(1)
    
    # Install dependencies
    if not install_dependencies():
        sys.exit(1)
    
    # Check credentials
    check_credentials()
    
    # Check API key
    check_api_key()
    
    print("\n" + "=" * 40)
    print("🎉 Setup completed!")
    print("\nNext steps:")
    print("1. Activate the virtual environment:")
    if os.name == 'nt':  # Windows
        print("   venv\\Scripts\\activate")
    else:  # macOS/Linux
        print("   source venv/bin/activate")
    
    print("2. Add your credentials.json file to the project root")
    print("3. Set your GOOGLE_MAPS_API_KEY environment variable")
    print("4. Run the application:")
    print("   python src/main.py")
    
    print("\nFor detailed instructions, see README.md")


if __name__ == "__main__":
    main()


