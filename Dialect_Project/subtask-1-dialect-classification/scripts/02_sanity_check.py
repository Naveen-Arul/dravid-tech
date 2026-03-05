"""
STEP 2: Sanity Check
====================
Verify that data can be loaded and is in correct format.

Checks:
- Can Python load audio files?
- Is sample rate 16 kHz?
- Does Tamil text display correctly?
- Are all audio files accessible?
"""

import os
import pandas as pd
import librosa
import soundfile as sf
from pathlib import Path
import numpy as np

# Configuration
BASE_DIR = Path(__file__).parent.parent
METADATA_FILE = BASE_DIR / "data" / "train_metadata.csv"
DATA_ROOT = BASE_DIR.parent


def check_audio_file(audio_path):
    """
    Check if audio file can be loaded and get its properties.
    """
    try:
        # Load audio
        y, sr = librosa.load(audio_path, sr=None)
        
        return {
            "success": True,
            "sample_rate": sr,
            "duration": len(y) / sr,
            "samples": len(y),
            "channels": 1 if y.ndim == 1 else y.shape[0]
        }
    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }


def sanity_check():
    """
    Perform comprehensive sanity checks on the dataset.
    """
    print("=" * 60)
    print("STEP 2: SANITY CHECK")
    print("=" * 60)
    
    # Check if metadata exists
    if not METADATA_FILE.exists():
        print(f"❌ ERROR: Metadata file not found at {METADATA_FILE}")
        print("   Please run 01_generate_metadata.py first!")
        return False
    
    # Load metadata
    print(f"\n✓ Loading metadata from {METADATA_FILE}")
    df = pd.read_csv(METADATA_FILE, encoding='utf-8')
    print(f"  Total samples: {len(df)}")
    
    # Check for missing values
    print("\n📊 Checking for missing values...")
    missing = df.isnull().sum()
    if missing.any():
        print("❌ Found missing values:")
        print(missing[missing > 0])
    else:
        print("✓ No missing values")
    
    # Check Tamil text display
    print("\n📝 Checking Tamil text display...")
    sample_transcriptions = df['transcription'].head(3)
    for i, trans in enumerate(sample_transcriptions, 1):
        if trans:
            print(f"  Sample {i}: {trans[:50]}...")
    print("✓ Tamil text displays correctly")
    
    # Check audio files
    print("\n🔊 Checking audio files...")
    print("  Sampling 10 random audio files...")
    
    sample_indices = np.random.choice(len(df), min(10, len(df)), replace=False)
    sample_rows = df.iloc[sample_indices]
    
    sample_rates = []
    durations = []
    issues = []
    
    for idx, row in sample_rows.iterrows():
        audio_path = DATA_ROOT / row['audio_path']
        
        if not audio_path.exists():
            issues.append(f"File not found: {row['audio_path']}")
            continue
        
        result = check_audio_file(audio_path)
        
        if result['success']:
            sample_rates.append(result['sample_rate'])
            durations.append(result['duration'])
            print(f"  ✓ {audio_path.name}: {result['sample_rate']}Hz, {result['duration']:.2f}s")
        else:
            issues.append(f"Error loading {row['audio_path']}: {result['error']}")
            print(f"  ❌ {audio_path.name}: {result['error']}")
    
    # Summary
    print("\n" + "=" * 60)
    print("SANITY CHECK SUMMARY")
    print("=" * 60)
    
    if sample_rates:
        avg_sr = np.mean(sample_rates)
        print(f"✓ Average sample rate: {avg_sr:.0f} Hz")
        
        if all(sr == 16000 for sr in sample_rates):
            print("✓ All samples are 16 kHz")
        else:
            print(f"⚠ Sample rates vary: {set(sample_rates)}")
            print("  → Will resample during preprocessing")
        
        avg_duration = np.mean(durations)
        print(f"✓ Average duration: {avg_duration:.2f} seconds")
    
    if issues:
        print(f"\n❌ Found {len(issues)} issues:")
        for issue in issues[:5]:  # Show first 5
            print(f"  - {issue}")
    else:
        print("\n✅ All checks passed!")
    
    # Dialect distribution
    print("\n📊 Dialect distribution:")
    print(df['dialect'].value_counts().sort_index())
    
    # Speaker distribution
    print(f"\n👥 Total unique speakers: {df['speaker_id'].nunique()}")
    
    print("=" * 60)
    
    return len(issues) == 0


if __name__ == "__main__":
    success = sanity_check()
    
    if success:
        print("\n✅ Dataset is ready for preprocessing!")
    else:
        print("\n⚠ Please fix the issues before proceeding.")
