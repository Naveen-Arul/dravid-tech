"""
STEP 4: Extract MFCC Features
==============================
Extract MFCC features from preprocessed audio files.

For each audio:
- Extract 40 MFCC coefficients
- Compute mean and std across time
- Concatenate to create fixed-length feature vector

Output:
- features/X.npy: Feature matrix (samples, features)
- features/y.npy: Labels (samples,)
- features/feature_info.txt: Feature information
"""

import os
import pandas as pd
import librosa
import numpy as np
from pathlib import Path
from tqdm import tqdm
from sklearn.preprocessing import LabelEncoder

# Configuration
BASE_DIR = Path(__file__).parent.parent
METADATA_FILE = BASE_DIR / "data" / "train_metadata_processed.csv"
PROCESSED_AUDIO_DIR = BASE_DIR / "processed_audio"
OUTPUT_DIR = BASE_DIR / "features"

# MFCC parameters
N_MFCC = 40  # Number of MFCC coefficients
TARGET_SR = 16000


def extract_mfcc_features(audio_path):
    """
    Extract MFCC features from audio file.
    
    Returns: Feature vector (mean + std of MFCCs)
    """
    try:
        # Load audio
        y, sr = librosa.load(audio_path, sr=TARGET_SR, mono=True)
        
        # Extract MFCCs
        mfccs = librosa.feature.mfcc(y=y, sr=sr, n_mfcc=N_MFCC)
        
        # Compute statistics
        mfcc_mean = np.mean(mfccs, axis=1)
        mfcc_std = np.std(mfccs, axis=1)
        
        # Concatenate
        features = np.concatenate([mfcc_mean, mfcc_std])
        
        return features
        
    except Exception as e:
        print(f"Error extracting features from {audio_path}: {e}")
        return None


def extract_all_features():
    """
    Extract features from all preprocessed audio files.
    """
    print("=" * 60)
    print("STEP 4: MFCC FEATURE EXTRACTION")
    print("=" * 60)
    
    # Load metadata
    if not METADATA_FILE.exists():
        # Try original metadata
        alt_metadata = BASE_DIR / "data" / "train_metadata.csv"
        if alt_metadata.exists():
            print("⚠ Using original metadata (processed version not found)")
            df = pd.read_csv(alt_metadata, encoding='utf-8')
            # Check if processed audio exists
            if not PROCESSED_AUDIO_DIR.exists():
                print("❌ ERROR: Preprocessed audio not found!")
                print("   Please run 03_preprocess_audio.py first!")
                return
        else:
            print(f"❌ ERROR: Metadata file not found!")
            print("   Please run 01_generate_metadata.py first!")
            return
    else:
        df = pd.read_csv(METADATA_FILE, encoding='utf-8')
    
    print(f"Total samples: {len(df)}")
    print(f"MFCC coefficients: {N_MFCC}")
    print(f"Feature dimension: {N_MFCC * 2} (mean + std)")
    
    # Encode labels
    label_encoder = LabelEncoder()
    y_encoded = label_encoder.fit_transform(df['dialect'])
    
    print(f"\nDialect encoding:")
    for i, label in enumerate(label_encoder.classes_):
        print(f"  {label}: {i}")
    
    # Extract features
    X_list = []
    y_list = []
    failed_count = 0
    
    print("\nExtracting MFCC features...")
    for idx, row in tqdm(df.iterrows(), total=len(df), desc="Extracting"):
        # Get audio path
        if 'processed_audio_path' in df.columns:
            audio_path = BASE_DIR / row['processed_audio_path']
        else:
            # Use processed audio directly
            audio_file = Path(row['audio_path']).name
            audio_path = PROCESSED_AUDIO_DIR / audio_file
        
        # Check if file exists
        if not audio_path.exists():
            # Try original path
            audio_path = BASE_DIR.parent / row['audio_path']
            if not audio_path.exists():
                failed_count += 1
                continue
        
        # Extract features
        features = extract_mfcc_features(audio_path)
        
        if features is not None:
            X_list.append(features)
            y_list.append(y_encoded[idx])
        else:
            failed_count += 1
    
    # Convert to arrays
    X = np.array(X_list)
    y = np.array(y_list)
    
    # Save features
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    
    np.save(OUTPUT_DIR / "X.npy", X)
    np.save(OUTPUT_DIR / "y.npy", y)
    
    # Save label encoder
    np.save(OUTPUT_DIR / "label_classes.npy", label_encoder.classes_)
    
    # Save feature info
    with open(OUTPUT_DIR / "feature_info.txt", 'w') as f:
        f.write("MFCC Feature Information\n")
        f.write("=" * 40 + "\n\n")
        f.write(f"Number of samples: {len(X)}\n")
        f.write(f"Feature dimension: {X.shape[1]}\n")
        f.write(f"MFCC coefficients: {N_MFCC}\n")
        f.write(f"Feature type: Mean + Std\n\n")
        f.write("Dialect encoding:\n")
        for i, label in enumerate(label_encoder.classes_):
            count = np.sum(y == i)
            f.write(f"  {i}: {label} ({count} samples)\n")
    
    # Summary
    print("\n" + "=" * 60)
    print("FEATURE EXTRACTION SUMMARY")
    print("=" * 60)
    print(f"✓ Features extracted: {len(X)}")
    print(f"✓ Feature dimension: {X.shape[1]}")
    print(f"✓ Failed: {failed_count}")
    print(f"\n✓ Saved files:")
    print(f"  - {OUTPUT_DIR / 'X.npy'} (shape: {X.shape})")
    print(f"  - {OUTPUT_DIR / 'y.npy'} (shape: {y.shape})")
    print(f"  - {OUTPUT_DIR / 'label_classes.npy'}")
    print(f"  - {OUTPUT_DIR / 'feature_info.txt'}")
    
    print(f"\n✓ Samples per dialect:")
    for i, label in enumerate(label_encoder.classes_):
        count = np.sum(y == i)
        print(f"  {label}: {count}")
    
    print("=" * 60)


if __name__ == "__main__":
    extract_all_features()
