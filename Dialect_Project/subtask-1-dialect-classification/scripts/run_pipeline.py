"""
RUN COMPLETE PIPELINE
=====================
Execute all steps in sequence:
1. Generate metadata
2. Sanity check
3. Preprocess audio
4. Extract features
5. Train classifier

This is the master script to run everything.
"""

import sys
from pathlib import Path

# Add scripts directory to path
BASE_DIR = Path(__file__).parent.parent
sys.path.insert(0, str(BASE_DIR / "scripts"))

# Import all step modules
try:
    import importlib.util
    
    def run_script(script_name):
        """Run a script by importing and executing it."""
        script_path = BASE_DIR / "scripts" / script_name
        spec = importlib.util.spec_from_file_location("module", script_path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return True
    
except Exception as e:
    print(f"Error: {e}")
    sys.exit(1)


def run_pipeline():
    """
    Execute complete Phase 1 pipeline.
    """
    print("\n" + "=" * 70)
    print(" " * 15 + "PHASE 1 - COMPLETE PIPELINE")
    print(" " * 10 + "Tamil Dialect Classification")
    print("=" * 70 + "\n")
    
    steps = [
        ("01_generate_metadata.py", "Generate Master Metadata"),
        ("02_sanity_check.py", "Sanity Check"),
        ("03_preprocess_audio.py", "Preprocess Audio"),
        ("04_extract_features.py", "Extract MFCC Features"),
        ("05_train_classifier.py", "Train Baseline Classifiers")
    ]
    
    for i, (script, description) in enumerate(steps, 1):
        print(f"\n{'='*70}")
        print(f"STEP {i}/{len(steps)}: {description}")
        print(f"{'='*70}\n")
        
        try:
            run_script(script)
            print(f"\n✅ Step {i} completed successfully!\n")
        except Exception as e:
            print(f"\n❌ Error in Step {i}: {e}\n")
            print("Pipeline halted. Please fix the error and try again.")
            return False
    
    print("\n" + "=" * 70)
    print(" " * 15 + "🎉 PHASE 1 COMPLETE! 🎉")
    print("=" * 70)
    print("\n✅ All deliverables generated:")
    print("   ✓ train_metadata.csv")
    print("   ✓ Preprocessed audio")
    print("   ✓ MFCC features (X.npy, y.npy)")
    print("   ✓ Trained models (SVM, Random Forest)")
    print("   ✓ Macro F1-Score reported")
    print("   ✓ Confusion matrices")
    print("\n📂 Check the following directories:")
    print(f"   - data/")
    print(f"   - processed_audio/")
    print(f"   - features/")
    print(f"   - models/")
    print(f"   - results/")
    print("\n" + "=" * 70 + "\n")
    
    return True


if __name__ == "__main__":
    success = run_pipeline()
    sys.exit(0 if success else 1)
