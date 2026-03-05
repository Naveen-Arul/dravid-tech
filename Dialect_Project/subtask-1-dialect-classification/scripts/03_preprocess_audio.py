"""
STEP 3: Audio Preprocessing
============================
Preprocess all audio files:
1. Convert to mono
2. Resample to 16 kHz
3. Trim silence (start/end)
4. Normalize volume

Output: processed_audio/ folder with same structure
"""

import os
import pandas as pd
import librosa
import soundfile as sf
from pathlib import Path
from tqdm import tqdm
import numpy as np

# Configuration
BASE_DIR = Path(__file__).parent.parent
METADATA_FILE = BASE_DIR / "data" / "train_metadata.csv"
DATA_ROOT = BASE_DIR.parent
OUTPUT_DIR = BASE_DIR / "processed_audio"

TARGET_SR = 16000  # Target sample rate
TOP_DB = 20  # Threshold for silence removal


def preprocess_audio(audio_path, output_path):
    """
    Preprocess a single audio file.
    
    Steps:
    1. Load audio
    2. Convert to mono (if needed)
    3. Resample to 16 kHz
    4. Trim silence
    5. Normalize volume
    
    Returns: True if successful, False otherwise
    """
    try:
        # Load audio (librosa automatically converts to mono)
        y, sr = librosa.load(audio_path, sr=TARGET_SR, mono=True)
        
        # Trim silence from start and end
        y_trimmed, _ = librosa.effects.trim(y, top_db=TOP_DB)
        
        # Normalize to [-1, 1] range
        if len(y_trimmed) > 0:
            max_val = np.abs(y_trimmed).max()
            if max_val > 0:
                y_normalized = y_trimmed / max_val
            else:
                y_normalized = y_trimmed
        else:
            y_normalized = y_trimmed
        
        # Save processed audio
        output_path.parent.mkdir(parents=True, exist_ok=True)
        sf.write(output_path, y_normalized, TARGET_SR)
        
        return True
        
    except Exception as e:
        print(f"Error processing {audio_path}: {e}")
        return False


def preprocess_all():
    """
    Preprocess all audio files in the dataset.
    """
    print("=" * 60)
    print("STEP 3: AUDIO PREPROCESSING")
    print("=" * 60)
    
    # Load metadata
    if not METADATA_FILE.exists():
        print(f"❌ ERROR: Metadata file not found at {METADATA_FILE}")
        print("   Please run 01_generate_metadata.py first!")
        return
    
    df = pd.read_csv(METADATA_FILE, encoding='utf-8')
    print(f"Total samples to process: {len(df)}")
    
    # Create output directory
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    
    # Process each audio file
    success_count = 0
    failed_files = []
    
    print("\nProcessing audio files...")
    for idx, row in tqdm(df.iterrows(), total=len(df), desc="Preprocessing"):
        # Input path
        input_path = DATA_ROOT / row['audio_path']
        
        # Output path (maintain same structure)
        relative_path = Path(row['audio_path'])
        output_path = OUTPUT_DIR / relative_path.name
        
        # Skip if already processed
        if output_path.exists():
            success_count += 1
            continue
        
        # Check if input exists
        if not input_path.exists():
            failed_files.append((str(input_path), "File not found"))
            continue
        
        # Preprocess
        if preprocess_audio(input_path, output_path):
            success_count += 1
        else:
            failed_files.append((str(input_path), "Processing failed"))
    
    # Update metadata with processed paths
    df['processed_audio_path'] = df['audio_path'].apply(
        lambda x: f"processed_audio/{Path(x).name}"
    )
    
    # Save updated metadata
    updated_metadata_path = BASE_DIR / "data" / "train_metadata_processed.csv"
    df.to_csv(updated_metadata_path, index=False, encoding='utf-8')
    
    # Summary
    print("\n" + "=" * 60)
    print("PREPROCESSING SUMMARY")
    print("=" * 60)
    print(f"✓ Successfully processed: {success_count}/{len(df)}")
    print(f"✓ Output directory: {OUTPUT_DIR}")
    print(f"✓ Updated metadata: {updated_metadata_path}")
    
    if failed_files:
        print(f"\n❌ Failed to process {len(failed_files)} files:")
        for file, reason in failed_files[:5]:
            print(f"  - {file}: {reason}")
    
    print("\n✓ All audio files preprocessed with:")
    print("  - Mono conversion")
    print("  - 16 kHz sample rate")
    print("  - Silence trimming")
    print("  - Volume normalization")
    print("=" * 60)


if __name__ == "__main__":
    preprocess_all()
