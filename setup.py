#!/usr/bin/env python3
"""
Quick setup script for Sauce Labs Demo App Test Automation
"""

import os
import sys
import subprocess

def run_command(command):
    """Run shell command and return result"""
    try:
        result = subprocess.run(command, shell=True, capture_output=True, text=True)
        return result.returncode == 0, result.stdout, result.stderr
    except Exception as e:
        return False, "", str(e)

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 8):
        print("❌ Python 3.8+ is required. Current version:", sys.version)
        return False
    print("✅ Python version:", sys.version.split()[0])
    return True

def setup_virtual_environment():
    """Create and setup virtual environment"""
    print("\n📦 Setting up virtual environment...")

    if not os.path.exists("venv"):
        success, stdout, stderr = run_command("C:\\Users\\shilp_xy1uyyy\\AppData\\Local\\Programs\\Python\\Python39\\python.exe -m venv venv")
        if not success:
            print("❌ Failed to create virtual environment:", stderr)
            return False
        print("✅ Virtual environment created")
    else:
        print("✅ Virtual environment already exists")

    return True

def install_dependencies():
    """Install required dependencies"""
    print("\n📚 Installing dependencies...")

    # Activate virtual environment and install packages
    if os.name == 'nt':  # Windows
        activate_cmd = "venv\\Scripts\\activate && "
    else:  # Unix/MacOS
        activate_cmd = "source venv/bin/activate && "

    install_cmd = activate_cmd + "pip install -r requirements.txt"
    success, stdout, stderr = run_command(install_cmd)

    if not success:
        print("❌ Failed to install dependencies:", stderr)
        return False

    print("✅ Dependencies installed successfully")
    return True

def create_directories():
    """Create necessary directories"""
    print("\n📁 Creating directories...")

    directories = ["screenshots", "reports", "allure-results"]
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
        print(f"✅ Created directory: {directory}")

    return True

def check_browserstack_credentials():
    """Check if BrowserStack credentials are set"""
    print("\n🔐 Checking BrowserStack credentials...")

    username = os.getenv('BROWSERSTACK_USERNAME')
    access_key = os.getenv('BROWSERSTACK_ACCESS_KEY')

    if not username or not access_key:
        print("⚠️  BrowserStack credentials not found in environment variables")
        print("Please set the following environment variables:")
        print("export BROWSERSTACK_USERNAME='your_username'")
        print("export BROWSERSTACK_ACCESS_KEY='your_access_key'")
        print("\nOr copy .env.example to .env and update with your credentials")
        return False

    print("✅ BrowserStack credentials found")
    return True

def main():
    """Main setup function"""
    print("🚀 Sauce Labs Demo App Test Automation Setup")
    print("=" * 50)

    # Check Python version
    if not check_python_version():
        sys.exit(1)

    # Setup virtual environment
    if not setup_virtual_environment():
        sys.exit(1)

    # Install dependencies
    if not install_dependencies():
        sys.exit(1)

    # Create directories
    if not create_directories():
        sys.exit(1)

    # Check credentials
    credentials_ok = check_browserstack_credentials()

    print("\n" + "=" * 50)
    print("✅ Setup completed successfully!")
    print("\nNext steps:")
    print("1. Set your BrowserStack credentials (if not already done)")
    print("2. Run tests: ./run_tests.sh android")
    print("3. Or run manually: pytest tests/ --platform=android -v")

    if not credentials_ok:
        print("\n⚠️  Remember to set BrowserStack credentials before running tests!")

if __name__ == "__main__":
    main()
