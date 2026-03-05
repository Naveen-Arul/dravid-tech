"""
STEP 1: Generate Master Metadata File
======================================
This script creates train_metadata.csv by reading all transcription files
and matching them with audio files.

Output: data/train_metadata.csv
Columns: audio_path, dialect, transcription, speaker_id
"""

import os
import pandas as pd
from pathlib import Path
from tqdm import tqdm

# Configuration
BASE_DIR = Path(__file__).parent.parent
DATA_SOURCE = BASE_DIR.parent / "Dialect_Based_Speech_Recognition" / "Train"
OUTPUT_FILE = BASE_DIR / "data" / "train_metadata.csv"

# Dialect mapping
DIALECT_MAPPING = {
    "Central_Dialect": {"label": "Central", "code": "THA"},
    "Northern_Dialect": {"label": "Northern", "code": "CH"},
    "Southern_Dialect": {"label": "Southern", "code": "S"},
    "Western_Dialect": {"label": "Western", "code": "KG"}
}


def parse_transcription_file(text_file_path):
    """
    Parse a transcription text file.
    Format: audio_filename transcription
    
    Returns: dict {audio_filename: transcription}
    """
    transcriptions = {}
    
    try:
        with open(text_file_path, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                
                # Split at first space
                parts = line.split(' ', 1)
                if len(parts) == 2:
                    audio_name, transcription = parts
                    transcriptions[audio_name] = transcription
    except Exception as e:
        print(f"Error reading {text_file_path}: {e}")
    
    return transcriptions


def generate_metadata():
    """
    Generate master metadata CSV file.
    """
    print("=" * 60)
    print("STEP 1: GENERATING MASTER METADATA FILE")
    print("=" * 60)
    
    metadata_rows = []
    
    # Iterate through each dialect folder
    for dialect_folder in sorted(DATA_SOURCE.iterdir()):
        if not dialect_folder.is_dir():
            continue
        
        dialect_name = dialect_folder.name
        if dialect_name not in DIALECT_MAPPING:
            continue
        
        dialect_label = DIALECT_MAPPING[dialect_name]["label"]
        dialect_code = DIALECT_MAPPING[dialect_name]["code"]
        
        print(f"\nProcessing {dialect_label} Dialect ({dialect_code})...")
        
        # Find all text files
        text_files = list(dialect_folder.glob("*_Text.txt"))
        print(f"  Found {len(text_files)} speaker text files")
        
        for text_file in tqdm(text_files, desc=f"  {dialect_label}"):
            # Extract speaker ID
            speaker_id = text_file.stem.replace("_Text", "")
            
            # Find corresponding audio folder
            audio_folder = dialect_folder / f"{speaker_id}_audio"
            
            if not audio_folder.exists():
                print(f"  Warning: Audio folder not found for {speaker_id}")
                continue
            
            # Parse transcriptions
            transcriptions = parse_transcription_file(text_file)
            
            # Match with audio files
            audio_files = list(audio_folder.glob("*.wav"))
            
            for audio_file in audio_files:
                # Get audio filename without extension
                audio_name = audio_file.stem
                
                # Get transcription
                transcription = transcriptions.get(audio_name, "")
                
                # Create relative path from project root
                relative_path = audio_file.relative_to(BASE_DIR.parent)
                
                # Add to metadata
                metadata_rows.append({
                    "audio_path": str(relative_path).replace("\\", "/"),
                    "dialect": dialect_label,
                    "transcription": transcription,
                    "speaker_id": speaker_id
                })
    
    # Create DataFrame
    df = pd.DataFrame(metadata_rows)
    
    # Save to CSV
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUTPUT_FILE, index=False, encoding='utf-8')
    
    # Print statistics
    print("\n" + "=" * 60)
    print("METADATA GENERATION COMPLETE")
    print("=" * 60)
    print(f"Total samples: {len(df)}")
    print(f"\nSamples per dialect:")
    print(df['dialect'].value_counts().sort_index())
    print(f"\nTotal speakers: {df['speaker_id'].nunique()}")
    print(f"\nSaved to: {OUTPUT_FILE}")
    print("=" * 60)
    
    return df


if __name__ == "__main__":
    df = generate_metadata()
    
    # Display sample
    print("\nSample rows:")
    print(df.head(10).to_string())
