"""
Environment Setup Checker
=========================
Verify that all required packages are installed and dataset is accessible.
"""

import sys
from pathlib import Path

def check_python_version():
    """Check Python version."""
    version = sys.version_info
    print(f"Python version: {version.major}.{version.minor}.{version.micro}")
    
    if version.major == 3 and version.minor >= 7:
        print("✅ Python version OK")
        return True
    else:
        print("❌ Python 3.7+ required")
        return False


def check_packages():
    """Check if all required packages are installed."""
    required_packages = [
        'numpy',
        'pandas',
        'librosa',
        'soundfile',
        'scipy',
        'sklearn',
        'matplotlib',
        'seaborn',
        'tqdm',
        'joblib'
    ]
    
    print("\nChecking required packages...")
    all_ok = True
    
    for package in required_packages:
        try:
            if package == 'sklearn':
                __import__('sklearn')
                import sklearn
                version = sklearn.__version__
            else:
                module = __import__(package)
                version = getattr(module, '__version__', 'unknown')
            
            print(f"  ✅ {package:15s} {version}")
        except ImportError:
            print(f"  ❌ {package:15s} NOT INSTALLED")
            all_ok = False
    
    return all_ok


def check_dataset():
    """Check if dataset is accessible."""
    BASE_DIR = Path(__file__).parent.parent
    dataset_path = BASE_DIR.parent / "Dialect_Based_Speech_Recognition"
    
    print(f"\nChecking dataset...")
    print(f"Looking for: {dataset_path}")
    
    if not dataset_path.exists():
        print(f"❌ Dataset folder not found!")
        print(f"   Expected location: {dataset_path}")
        return False
    
    print(f"✅ Dataset folder found")
    
    # Check dialect folders
    dialects = ["Central_Dialect", "Northern_Dialect", "Southern_Dialect", "Western_Dialect"]
    train_path = dataset_path / "Train"
    
    if not train_path.exists():
        print(f"❌ Train folder not found")
        return False
    
    all_ok = True
    for dialect in dialects:
        dialect_path = train_path / dialect
        if dialect_path.exists():
            print(f"  ✅ {dialect}")
        else:
            print(f"  ❌ {dialect} NOT FOUND")
            all_ok = False
    
    return all_ok


def check_directories():
    """Check if project directories exist."""
    BASE_DIR = Path(__file__).parent.parent
    
    print("\nChecking project directories...")
    
    dirs = ['data', 'scripts', 'features', 'models', 'results', 'processed_audio']
    all_ok = True
    
    for dir_name in dirs:
        dir_path = BASE_DIR / dir_name
        if dir_path.exists():
            print(f"  ✅ {dir_name}/")
        else:
            print(f"  ⚠ {dir_name}/ (will be created)")
    
    return True


def main():
    """Run all checks."""
    print("=" * 60)
    print("PHASE 1 - ENVIRONMENT SETUP CHECKER")
    print("=" * 60)
    
    checks = [
        ("Python Version", check_python_version),
        ("Required Packages", check_packages),
        ("Dataset Accessibility", check_dataset),
        ("Project Directories", check_directories)
    ]
    
    results = []
    
    for check_name, check_func in checks:
        result = check_func()
        results.append((check_name, result))
    
    # Summary
    print("\n" + "=" * 60)
    print("SUMMARY")
    print("=" * 60)
    
    all_passed = all(result for _, result in results)
    
    for check_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status:8s} {check_name}")
    
    print("=" * 60)
    
    if all_passed:
        print("\n🎉 All checks passed! Ready to run the pipeline.")
        print("\nNext step:")
        print("  python scripts/run_pipeline.py")
    else:
        print("\n⚠ Some checks failed. Please fix the issues above.")
        print("\nTo install missing packages:")
        print("  pip install -r requirements.txt")
    
    print()


if __name__ == "__main__":
    main()
