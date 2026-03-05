"""
Complete Pipeline Runner for Tamil ASR
Runs all steps sequentially: prepare data → train → predict
"""

import subprocess
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).parent.parent


def run_command(script_name, description):
    """Run a Python script and handle errors."""
    print("\n" + "="*70)
    print(f"STEP: {description}")
    print("="*70)
    
    script_path = PROJECT_ROOT / "scripts" / script_name
    
    try:
        result = subprocess.run(
            [sys.executable, str(script_path)],
            check=True,
            capture_output=False,
            text=True
        )
        print(f"✅ {description} - COMPLETED")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} - FAILED")
        print(f"Error: {e}")
        return False


def main():
    """Run complete pipeline."""
    print("\n" + "="*70)
    print("TAMIL ASR - COMPLETE PIPELINE")
    print("Wav2Vec2-based Automatic Speech Recognition")
    print("="*70)
    
    steps = [
        ("01_prepare_dataset.py", "Prepare Dataset (CSV)"),
        ("02_finetune_wav2vec2.py", "Fine-tune Wav2Vec2 Model"),
        ("03_generate_predictions.py", "Generate Predictions"),
    ]
    
    for script, description in steps:
        success = run_command(script, description)
        if not success:
            print("\n❌ Pipeline stopped due to error")
            print(f"Failed at: {description}")
            return
    
    print("\n" + "="*70)
    print("✅ PIPELINE COMPLETED SUCCESSFULLY")
    print("="*70)
    print("\n📦 Submission files ready in: Dravid-Tech-Builders/")
    print("   - Dravid-Tech-Builders_Recognition_Run1.txt")
    print("   - Dravid-Tech-Builders_Recognition_Run2.txt")
    print("   - Dravid-Tech-Builders_Recognition_Run3.txt")
    print("\n🎯 Next: Create ZIP and submit!")
    print()


if __name__ == "__main__":
    main()
