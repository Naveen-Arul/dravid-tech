"""
Step 1: Prepare Dataset for Tamil ASR
Converts the raw dataset into CSV format required for Wav2Vec2 fine-tuning.
"""

import os
import pandas as pd
from pathlib import Path
from tqdm import tqdm

# Paths
PROJECT_ROOT = Path(__file__).parent.parent
DATASET_ROOT = PROJECT_ROOT.parent.parent / "Dialect_Based_Speech_Recognition"
TRAIN_DIR = DATASET_ROOT / "Train"
OUTPUT_DIR = PROJECT_ROOT / "data"

# Dialect folders
DIALECTS = {
    "Central_Dialect": "THA",
    "Northern_Dialect": "CH",
    "Southern_Dialect": "S",
    "Western_Dialect": "KG"
}


def parse_text_file(text_file_path):
    """
    Parse speaker text file to extract (audio_filename, transcription) pairs.
    
    Format in text file:
    Line 1: audio_file_1 transcription_1
    Line 2: audio_file_2 transcription_2
    ...
    """
    audio_text_pairs = []
    
    try:
        with open(text_file_path, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                
                # Split at first space: filename + text
                parts = line.split(' ', 1)
                if len(parts) == 2:
                    audio_filename, transcription = parts
                    audio_text_pairs.append({
                        'audio_filename': audio_filename,
                        'transcription': transcription
                    })
    except Exception as e:
        print(f"Error reading {text_file_path}: {e}")
    
    return audio_text_pairs


def create_dataset_csv():
    """Create CSV dataset with (audio_path, text, dialect, speaker_id) columns."""
    
    all_data = []
    
    print("\n" + "="*60)
    print("PREPARING TAMIL ASR DATASET")
    print("="*60)
    
    # Process each dialect
    for dialect_folder, dialect_code in DIALECTS.items():
        dialect_path = TRAIN_DIR / dialect_folder
        
        if not dialect_path.exists():
            print(f"⚠️ Warning: {dialect_path} not found")
            continue
        
        print(f"\nProcessing {dialect_folder}...")
        
        # Find all text files
        text_files = sorted(dialect_path.glob("*_Text.txt"))
        
        for text_file in tqdm(text_files, desc=f"{dialect_folder}"):
            # Extract speaker ID (e.g., SP1_THA from SP1_THA_Text.txt)
            speaker_id = text_file.stem.replace("_Text", "")
            
            # Get corresponding audio folder
            audio_folder = dialect_path / f"{speaker_id}_audio"
            
            if not audio_folder.exists():
                print(f"⚠️ Warning: Audio folder not found: {audio_folder}")
                continue
            
            # Parse text file
            audio_text_pairs = parse_text_file(text_file)
            
            # Create dataset entries
            for pair in audio_text_pairs:
                audio_filename = pair['audio_filename']
                transcription = pair['transcription']
                
                # Construct audio path
                audio_path = audio_folder / f"{audio_filename}.wav"
                
                if audio_path.exists():
                    all_data.append({
                        'audio_path': str(audio_path.relative_to(DATASET_ROOT)),
                        'text': transcription,
                        'dialect': dialect_folder.replace("_Dialect", ""),
                        'speaker_id': speaker_id,
                        'duration': None  # Will be filled during training if needed
                    })
                else:
                    # Try without .wav extension (might already be there)
                    audio_path_alt = audio_folder / audio_filename
                    if audio_path_alt.exists():
                        all_data.append({
                            'audio_path': str(audio_path_alt.relative_to(DATASET_ROOT)),
                            'text': transcription,
                            'dialect': dialect_folder.replace("_Dialect", ""),
                            'speaker_id': speaker_id,
                            'duration': None
                        })
    
    # Create DataFrame
    df = pd.DataFrame(all_data)
    
    print("\n" + "="*60)
    print("DATASET STATISTICS")
    print("="*60)
    print(f"Total samples: {len(df)}")
    print(f"\nSamples per dialect:")
    print(df['dialect'].value_counts().sort_index())
    print(f"\nTotal speakers: {df['speaker_id'].nunique()}")
    print(f"\nSample transcription length statistics:")
    df['text_length'] = df['text'].str.len()
    print(df['text_length'].describe())
    
    # Save full dataset
    output_file = OUTPUT_DIR / "train_full.csv"
    df.to_csv(output_file, index=False, encoding='utf-8')
    print(f"\n✅ Saved full dataset: {output_file}")
    print(f"   Total samples: {len(df)}")
    
    # Create train/validation split (90/10)
    from sklearn.model_selection import train_test_split
    
    train_df, val_df = train_test_split(
        df, 
        test_size=0.1, 
        random_state=42,
        stratify=df['dialect']  # Maintain dialect balance
    )
    
    # Save splits
    train_file = OUTPUT_DIR / "train.csv"
    val_file = OUTPUT_DIR / "val.csv"
    
    train_df.to_csv(train_file, index=False, encoding='utf-8')
    val_df.to_csv(val_file, index=False, encoding='utf-8')
    
    print(f"\n✅ Saved training set: {train_file}")
    print(f"   Samples: {len(train_df)}")
    print(f"\n✅ Saved validation set: {val_file}")
    print(f"   Samples: {len(val_df)}")
    
    # Sample preview
    print("\n" + "="*60)
    print("SAMPLE DATA (First 5 rows)")
    print("="*60)
    print(df[['audio_path', 'text', 'dialect', 'speaker_id']].head())
    
    return df


def main():
    """Main execution."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    
    df = create_dataset_csv()
    
    print("\n" + "="*60)
    print("✅ DATASET PREPARATION COMPLETE")
    print("="*60)
    print("\nNext step: Fine-tune Wav2Vec2 model")
    print("Run: python scripts/02_finetune_wav2vec2.py")
    print()


if __name__ == "__main__":
    main()
