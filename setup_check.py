"""Setup verification and dependency check script."""
import sys
import os

def check_python_version():
    """Check Python version."""
    print("Checking Python version...")
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print(f"  ❌ Python {version.major}.{version.minor} detected")
        print(f"     Requires Python 3.8 or higher")
        return False
    print(f"  ✓ Python {version.major}.{version.minor}.{version.micro}")
    return True


def check_dependencies():
    """Check if dependencies are installed."""
    print("\nChecking dependencies...")
    
    dependencies = {
        'sounddevice': 'Audio recording',
        'numpy': 'Numerical processing',
        'scipy': 'Audio I/O',
        'speech_recognition': 'Speech-to-text',
        'groq': 'AI classification',
        'pydantic': 'Data validation',
        'selenium': 'Browser automation',
        'webdriver_manager': 'WebDriver management',
        'pyautogui': 'Desktop automation',
        'fuzzywuzzy': 'Fuzzy matching',
        'dotenv': 'Environment variables'
    }
    
    missing = []
    installed = []
    
    for package, description in dependencies.items():
        try:
            if package == 'dotenv':
                __import__('dotenv')
            else:
                __import__(package)
            installed.append((package, description))
            print(f"  ✓ {package:20} - {description}")
        except ImportError:
            missing.append((package, description))
            print(f"  ❌ {package:20} - {description}")
    
    if missing:
        print(f"\n❌ Missing {len(missing)} dependencies")
        print("\nInstall with:")
        print("  pip install -r requirements.txt")
        return False
    else:
        print(f"\n✓ All {len(installed)} dependencies installed")
        return True


def check_env_file():
    """Check if .env file exists."""
    print("\nChecking configuration...")
    
    if not os.path.exists('.env'):
        print("  ⚠️  .env file not found")
        print("\n  Create .env file:")
        print("    1. Copy .env.example to .env")
        print("    2. Edit .env and add your GROQ_API_KEY")
        print("    3. Get free key at: https://console.groq.com/keys")
        return False
    
    print("  ✓ .env file exists")
    
    # Check if GROQ_API_KEY is set
    from dotenv import load_dotenv
    load_dotenv()
    
    api_key = os.getenv('GROQ_API_KEY')
    if not api_key:
        print("  ⚠️  GROQ_API_KEY not set in .env")
        print("     Assistant will use local classifier (limited accuracy)")
    else:
        print("  ✓ GROQ_API_KEY configured")
    
    return True


def check_microphone():
    """Check if microphone is available."""
    print("\nChecking microphone...")
    
    try:
        import sounddevice as sd
        devices = sd.query_devices()
        
        # Find default input device
        default_input = sd.query_devices(kind='input')
        
        print(f"  ✓ Microphone detected: {default_input['name']}")
        return True
        
    except Exception as e:
        print(f"  ❌ Microphone check failed: {e}")
        print("     Make sure microphone is connected")
        return False


def check_chrome():
    """Check if Chrome is installed."""
    print("\nChecking Google Chrome...")
    
    import platform
    import subprocess
    
    try:
        if platform.system() == 'Windows':
            # Check common Chrome installation paths
            paths = [
                r"C:\Program Files\Google\Chrome\Application\chrome.exe",
                r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
                os.path.expanduser(r"~\AppData\Local\Google\Chrome\Application\chrome.exe")
            ]
            
            for path in paths:
                if os.path.exists(path):
                    print("  ✓ Google Chrome installed")
                    return True
            
            print("  ⚠️  Chrome not found (browser automation may not work)")
            print("     Install from: https://www.google.com/chrome/")
            return False
        else:
            print("  ℹ️  Non-Windows system detected")
            return True
            
    except Exception as e:
        print(f"  ⚠️  Could not verify Chrome installation: {e}")
        return False


def main():
    """Run all checks."""
    print("=" * 60)
    print("ADVANCED VOICE ASSISTANT - SETUP VERIFICATION")
    print("=" * 60)
    
    results = []
    
    results.append(("Python Version", check_python_version()))
    results.append(("Dependencies", check_dependencies()))
    results.append(("Configuration", check_env_file()))
    results.append(("Microphone", check_microphone()))
    results.append(("Google Chrome", check_chrome()))
    
    print("\n" + "=" * 60)
    print("SUMMARY")
    print("=" * 60)
    
    for check_name, passed in results:
        status = "✓" if passed else "❌"
        print(f"{status} {check_name}")
    
    all_passed = all(result[1] for result in results[:3])  # First 3 are critical
    
    print("\n" + "=" * 60)
    
    if all_passed:
        print("✓ SETUP COMPLETE - Ready to run!")
        print("\nRun the assistant:")
        print("  python main.py")
    else:
        print("❌ SETUP INCOMPLETE - Please fix the issues above")
        print("\nQuick setup:")
        print("  1. pip install -r requirements.txt")
        print("  2. Copy .env.example to .env")
        print("  3. Add GROQ_API_KEY to .env")
        print("  4. Run: python main.py")
    
    print("=" * 60)


if __name__ == "__main__":
    main()
