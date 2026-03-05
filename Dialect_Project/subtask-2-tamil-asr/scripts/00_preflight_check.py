"""
Pre-flight Check: Verify Setup Before Training
Checks all dependencies, paths, and configurations.
"""

import sys
import os
from pathlib import Path

def check_python_version():
    """Check Python version."""
    print("Checking Python version...")
    version = sys.version_info
    if version.major >= 3 and version.minor >= 8:
        print(f"  ✅ Python {version.major}.{version.minor}.{version.micro}")
        return True
    else:
        print(f"  ❌ Python {version.major}.{version.minor}.{version.micro} (need 3.8+)")
        return False


def check_dependencies():
    """Check required packages."""
    print("\nChecking dependencies...")
    
    required = {
        'torch': 'PyTorch',
        'torchaudio': 'TorchAudio',
        'transformers': 'HuggingFace Transformers',
        'datasets': 'HuggingFace Datasets',
        'pandas': 'Pandas',
        'numpy': 'NumPy',
        'librosa': 'Librosa',
        'evaluate': 'HuggingFace Evaluate',
        'tqdm': 'tqdm'
    }
    
    missing = []
    for package, name in required.items():
        try:
            __import__(package)
            print(f"  ✅ {name}")
        except ImportError:
            print(f"  ❌ {name} (missing)")
            missing.append(package)
    
    if missing:
        print(f"\n⚠️  Install missing packages:")
        print(f"  pip install {' '.join(missing)}")
        return False
    
    return True


def check_gpu():
    """Check GPU availability."""
    print("\nChecking GPU...")
    try:
        import torch
        if torch.cuda.is_available():
            device_name = torch.cuda.get_device_name(0)
            print(f"  ✅ GPU available: {device_name}")
            print(f"  ℹ️  Training will use GPU (fast: 2-3 hours)")
            return True
        else:
            print(f"  ⚠️  No GPU available")
            print(f"  ℹ️  Training will use CPU (slow: 10-12 hours)")
            return True
    except Exception as e:
        print(f"  ❌ Error checking GPU: {e}")
        return False


def check_dataset():
    """Check dataset exists."""
    print("\nChecking dataset...")
    
    PROJECT_ROOT = Path(__file__).parent.parent
    DATASET_ROOT = PROJECT_ROOT.parent.parent / "Dialect_Based_Speech_Recognition"
    TRAIN_DIR = DATASET_ROOT / "Train"
    TEST_DIR = DATASET_ROOT / "Test"
    
    if not DATASET_ROOT.exists():
        print(f"  ❌ Dataset not found: {DATASET_ROOT}")
        return False
    
    if not TRAIN_DIR.exists():
        print(f"  ❌ Training data not found: {TRAIN_DIR}")
        return False
    
    if not TEST_DIR.exists():
        print(f"  ❌ Test data not found: {TEST_DIR}")
        return False
    
    # Count files
    dialects = ["Central_Dialect", "Northern_Dialect", "Southern_Dialect", "Western_Dialect"]
    train_count = 0
    for dialect in dialects:
        dialect_path = TRAIN_DIR / dialect
        if dialect_path.exists():
            text_files = list(dialect_path.glob("*_Text.txt"))
            train_count += len(text_files)
    
    test_files = list(TEST_DIR.glob("*.wav"))
    test_count = len(test_files)
    
    print(f"  ✅ Dataset found")
    print(f"  ℹ️  Training speakers: {train_count}")
    print(f"  ℹ️  Test files: {test_count}")
    
    if test_count != 579:
        print(f"  ⚠️  Expected 579 test files, found {test_count}")
    
    return True


def check_disk_space():
    """Check available disk space."""
    print("\nChecking disk space...")
    
    try:
        import shutil
        PROJECT_ROOT = Path(__file__).parent.parent
        total, used, free = shutil.disk_usage(PROJECT_ROOT)
        
        free_gb = free / (1024**3)
        print(f"  ℹ️  Free space: {free_gb:.1f} GB")
        
        if free_gb < 5:
            print(f"  ⚠️  Low disk space! Need at least 5GB")
            print(f"     - Model: ~1.5GB")
            print(f"     - Checkpoints: ~2GB")
            print(f"     - Data: ~1GB")
            return False
        else:
            print(f"  ✅ Sufficient disk space")
            return True
    except Exception as e:
        print(f"  ⚠️  Could not check disk space: {e}")
        return True


def check_directories():
    """Check required directories exist."""
    print("\nChecking directory structure...")
    
    PROJECT_ROOT = Path(__file__).parent.parent
    required_dirs = [
        PROJECT_ROOT / "scripts",
        PROJECT_ROOT / "data",
        PROJECT_ROOT / "models",
        PROJECT_ROOT / "results"
    ]
    
    all_exist = True
    for dir_path in required_dirs:
        if dir_path.exists():
            print(f"  ✅ {dir_path.name}/")
        else:
            print(f"  ❌ {dir_path.name}/ (missing)")
            all_exist = False
    
    return all_exist


def main():
    """Run all checks."""
    print("\n" + "="*60)
    print("PRE-FLIGHT CHECK - Tamil ASR Setup Verification")
    print("="*60)
    
    checks = [
        ("Python Version", check_python_version),
        ("Dependencies", check_dependencies),
        ("GPU Availability", check_gpu),
        ("Dataset", check_dataset),
        ("Disk Space", check_disk_space),
        ("Directory Structure", check_directories)
    ]
    
    results = []
    for name, check_func in checks:
        try:
            results.append(check_func())
        except Exception as e:
            print(f"\n❌ Error in {name}: {e}")
            results.append(False)
    
    print("\n" + "="*60)
    print("SUMMARY")
    print("="*60)
    
    passed = sum(results)
    total = len(results)
    
    for i, (name, _) in enumerate(checks):
        status = "✅ PASS" if results[i] else "❌ FAIL"
        print(f"{status} - {name}")
    
    print(f"\nResult: {passed}/{total} checks passed")
    
    if all(results):
        print("\n" + "="*60)
        print("✅ ALL CHECKS PASSED - READY TO START")
        print("="*60)
        print("\nRun the pipeline:")
        print("  python scripts/run_pipeline.py")
        print("\nOr step by step:")
        print("  python scripts/01_prepare_dataset.py")
        print("  python scripts/02_finetune_wav2vec2.py")
        print("  python scripts/03_generate_predictions.py")
    else:
        print("\n" + "="*60)
        print("⚠️  SOME CHECKS FAILED")
        print("="*60)
        print("\nPlease fix the issues above before proceeding.")
        print("\nCommon fixes:")
        print("  - Install dependencies: pip install -r requirements.txt")
        print("  - Verify dataset location")
        print("  - Free up disk space")
    
    print()


if __name__ == "__main__":
    main()
