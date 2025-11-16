"""
Test script to verify the installation and configuration
"""
import sys
import os
from pathlib import Path


def test_python_version():
    """Test Python version"""
    print("Testing Python version...")
    version = sys.version_info
    if version.major >= 3 and version.minor >= 8:
        print(f"✓ Python version: {version.major}.{version.minor}.{version.micro} (OK)")
        return True
    else:
        print(f"✗ Python version: {version.major}.{version.minor}.{version.micro} (Need 3.8+)")
        return False


def test_dependencies():
    """Test if required packages are installed"""
    print("\nTesting dependencies...")
    required_packages = [
        ('selenium', 'selenium'),
        ('webdriver_manager', 'webdriver-manager'),
        ('apscheduler', 'APScheduler'),
        ('tweepy', 'tweepy')
    ]
    
    all_installed = True
    for module_name, package_name in required_packages:
        try:
            __import__(module_name)
            print(f"✓ {package_name} is installed")
        except ImportError:
            print(f"✗ {package_name} is NOT installed")
            all_installed = False
    
    return all_installed


def test_directory_structure():
    """Test if required directories exist"""
    print("\nTesting directory structure...")
    required_dirs = ['src', 'data', 'logs']
    
    all_exist = True
    for dir_name in required_dirs:
        if Path(dir_name).exists():
            print(f"✓ Directory '{dir_name}' exists")
        else:
            print(f"✗ Directory '{dir_name}' does NOT exist")
            all_exist = False
    
    return all_exist


def test_config_file():
    """Test if config file exists"""
    print("\nTesting configuration file...")
    if Path('config.json').exists():
        print("✓ config.json exists")
        
        # Try to load it
        try:
            from src.config_loader import ConfigLoader
            loader = ConfigLoader()
            config = loader.load_config()
            print("✓ config.json is valid JSON")
            
            # Check required fields
            required_fields = ['tweet_url', 'image_path']
            missing_fields = []
            for field in required_fields:
                if not config.get(field):
                    missing_fields.append(field)
            
            if missing_fields:
                print(f"⚠ Missing required fields: {', '.join(missing_fields)}")
                return False
            else:
                print("✓ All required fields are present")
                return True
                
        except Exception as e:
            print(f"✗ Error loading config.json: {e}")
            return False
    else:
        print("⚠ config.json does NOT exist (you need to create it from config.example.json)")
        return False


def test_source_files():
    """Test if all source files exist"""
    print("\nTesting source files...")
    required_files = [
        'main.py',
        'src/__init__.py',
        'src/config_loader.py',
        'src/logger_setup.py',
        'src/twitter_api_client.py',
        'src/twitter_selenium_client.py',
        'src/comment_executor.py',
        'src/scheduler.py'
    ]
    
    all_exist = True
    for file_path in required_files:
        if Path(file_path).exists():
            print(f"✓ {file_path}")
        else:
            print(f"✗ {file_path} is missing")
            all_exist = False
    
    return all_exist


def main():
    """Main test function"""
    print("=" * 60)
    print("Twitter Auto-Comment System - Setup Test")
    print("=" * 60)
    
    tests = [
        ("Python Version", test_python_version),
        ("Dependencies", test_dependencies),
        ("Directory Structure", test_directory_structure),
        ("Source Files", test_source_files),
        ("Configuration File", test_config_file)
    ]
    
    results = {}
    for test_name, test_func in tests:
        try:
            results[test_name] = test_func()
        except Exception as e:
            print(f"\n✗ Error running test '{test_name}': {e}")
            results[test_name] = False
    
    # Summary
    print("\n" + "=" * 60)
    print("Test Summary")
    print("=" * 60)
    
    passed = sum(1 for v in results.values() if v)
    total = len(results)
    
    for test_name, result in results.items():
        status = "✓ PASS" if result else "✗ FAIL"
        print(f"{status} - {test_name}")
    
    print(f"\nTotal: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n🎉 All tests passed! The system is ready to use.")
        print("\nNext steps:")
        print("1. Edit config.json with your Twitter credentials")
        print("2. Place your image in the data folder")
        print("3. Run: python main.py")
    else:
        print("\n⚠ Some tests failed. Please fix the issues before running the system.")
        print("\nCommon fixes:")
        print("- Install dependencies: pip install -r requirements.txt")
        print("- Create config.json: copy config.example.json config.json")
    
    print("=" * 60)


if __name__ == "__main__":
    main()
