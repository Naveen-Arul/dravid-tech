"""
PHASE 2 - STEP 1: Extract Mel Spectrogram Features
===================================================
Extract Mel spectrograms from preprocessed audio for CNN input.

Preserves temporal information (no aggregation).
Output: 2D spectrogram (n_mels × time_frames)
"""

import os
import numpy as np
import pandas as pd
import librosa
from pathlib import Path
from tqdm import tqdm
from sklearn.preprocessing import LabelEncoder

# Configuration
BASE_DIR = Path(__file__).parent.parent
METADATA_FILE = BASE_DIR / "data" / "train_metadata_processed.csv"
PROCESSED_AUDIO_DIR = BASE_DIR / "processed_audio"
OUTPUT_DIR = BASE_DIR / "phase2_features"

# Mel Spectrogram parameters
TARGET_SR = 16000
N_MELS = 128  # Number of mel bands
N_FFT = 2048
HOP_LENGTH = 512
MAX_TIME_FRAMES = 300  # Fixed length for padding/truncating


def extract_mel_spectrogram(audio_path, max_frames=MAX_TIME_FRAMES):
    """
    Extract mel spectrogram from audio file.
    
    Returns: Mel spectrogram (n_mels, max_frames) in log scale
    """
    try:
        # Load audio
        y, sr = librosa.load(audio_path, sr=TARGET_SR, mono=True)
        
        # Extract mel spectrogram
        mel_spec = librosa.feature.melspectrogram(
            y=y,
            sr=sr,
            n_mels=N_MELS,
            n_fft=N_FFT,
            hop_length=HOP_LENGTH
        )
        
        # Convert to log scale (dB)
        mel_spec_db = librosa.power_to_db(mel_spec, ref=np.max)
        
        # Pad or truncate to fixed length
        if mel_spec_db.shape[1] < max_frames:
            # Pad with minimum value
            pad_width = max_frames - mel_spec_db.shape[1]
            mel_spec_db = np.pad(mel_spec_db, ((0, 0), (0, pad_width)), 
                                mode='constant', constant_values=mel_spec_db.min())
        else:
            # Truncate
            mel_spec_db = mel_spec_db[:, :max_frames]
        
        return mel_spec_db
        
    except Exception as e:
        print(f"Error processing {audio_path}: {e}")
        return None


def extract_all_features():
    """
    Extract mel spectrograms from all preprocessed audio files.
    """
    print("=" * 60)
    print("PHASE 2 - STEP 1: MEL SPECTROGRAM EXTRACTION")
    print("=" * 60)
    
    # Check if metadata exists
    if not METADATA_FILE.exists():
        alt_metadata = BASE_DIR / "data" / "train_metadata.csv"
        if alt_metadata.exists():
            print("⚠ Using original metadata")
            df = pd.read_csv(alt_metadata, encoding='utf-8')
        else:
            print("❌ ERROR: Metadata file not found!")
            return
    else:
        df = pd.read_csv(METADATA_FILE, encoding='utf-8')
    
    print(f"Total samples: {len(df)}")
    print(f"Mel bands: {N_MELS}")
    print(f"Max time frames: {MAX_TIME_FRAMES}")
    print(f"Output shape per sample: ({N_MELS}, {MAX_TIME_FRAMES})")
    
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
    
    print("\nExtracting Mel Spectrograms...")
    for idx, row in tqdm(df.iterrows(), total=len(df), desc="Extracting"):
        # Get audio path
        if 'processed_audio_path' in df.columns:
            audio_path = BASE_DIR / row['processed_audio_path']
        else:
            audio_file = Path(row['audio_path']).name
            audio_path = PROCESSED_AUDIO_DIR / audio_file
        
        # Check if file exists
        if not audio_path.exists():
            audio_path = BASE_DIR.parent / row['audio_path']
            if not audio_path.exists():
                failed_count += 1
                continue
        
        # Extract mel spectrogram
        mel_spec = extract_mel_spectrogram(audio_path)
        
        if mel_spec is not None:
            X_list.append(mel_spec)
            y_list.append(y_encoded[idx])
        else:
            failed_count += 1
    
    # Convert to arrays
    X = np.array(X_list)  # Shape: (N, n_mels, time_frames)
    y = np.array(y_list)
    
    # Add channel dimension for CNN: (N, n_mels, time_frames, 1)
    X = X[..., np.newaxis]
    
    # Save features
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    
    np.save(OUTPUT_DIR / "X_mel_spec.npy", X)
    np.save(OUTPUT_DIR / "y.npy", y)
    np.save(OUTPUT_DIR / "label_classes.npy", label_encoder.classes_)
    
    # Save feature info
    with open(OUTPUT_DIR / "feature_info.txt", 'w') as f:
        f.write("Mel Spectrogram Feature Information\n")
        f.write("=" * 40 + "\n\n")
        f.write(f"Number of samples: {len(X)}\n")
        f.write(f"Feature shape: {X.shape}\n")
        f.write(f"Mel bands: {N_MELS}\n")
        f.write(f"Time frames: {MAX_TIME_FRAMES}\n")
        f.write(f"Sample rate: {TARGET_SR} Hz\n")
        f.write(f"FFT size: {N_FFT}\n")
        f.write(f"Hop length: {HOP_LENGTH}\n\n")
        f.write("Dialect encoding:\n")
        for i, label in enumerate(label_encoder.classes_):
            count = np.sum(y == i)
            f.write(f"  {i}: {label} ({count} samples)\n")
    
    # Summary
    print("\n" + "=" * 60)
    print("MEL SPECTROGRAM EXTRACTION SUMMARY")
    print("=" * 60)
    print(f"✓ Features extracted: {len(X)}")
    print(f"✓ Feature shape: {X.shape}")
    print(f"  - Samples: {X.shape[0]}")
    print(f"  - Mel bands: {X.shape[1]}")
    print(f"  - Time frames: {X.shape[2]}")
    print(f"  - Channels: {X.shape[3]}")
    print(f"✓ Failed: {failed_count}")
    
    print(f"\n✓ Saved files:")
    print(f"  - {OUTPUT_DIR / 'X_mel_spec.npy'} (shape: {X.shape})")
    print(f"  - {OUTPUT_DIR / 'y.npy'} (shape: {y.shape})")
    print(f"  - {OUTPUT_DIR / 'label_classes.npy'}")
    print(f"  - {OUTPUT_DIR / 'feature_info.txt'}")
    
    print(f"\n✓ Samples per dialect:")
    for i, label in enumerate(label_encoder.classes_):
        count = np.sum(y == i)
        print(f"  {label}: {count}")
    
    print("=" * 60)
    print("\n✅ Ready for CNN training!")
    print("Next step: python phase2_scripts/02_train_cnn.py")


if __name__ == "__main__":
    extract_all_features()
