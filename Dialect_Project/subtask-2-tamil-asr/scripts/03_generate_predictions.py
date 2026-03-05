"""
Step 3: Generate Predictions for Test Set
Uses fine-tuned Wav2Vec2 model to transcribe test audio files.
"""

import os
import torch
import torchaudio
import pandas as pd
from pathlib import Path
from tqdm import tqdm
from transformers import Wav2Vec2ForCTC, Wav2Vec2Processor

# Paths
PROJECT_ROOT = Path(__file__).parent.parent
MODEL_DIR = PROJECT_ROOT / "models" / "wav2vec2-tamil-asr"
TEST_DIR = PROJECT_ROOT.parent.parent / "Dialect_Based_Speech_Recognition" / "Test"
SUBMISSION_DIR = PROJECT_ROOT.parent.parent / "Dravid-Tech-Builders"
RESULTS_DIR = PROJECT_ROOT / "results"


def load_audio(audio_path, target_sr=16000):
    """Load and preprocess audio file."""
    # Load audio
    speech_array, sampling_rate = torchaudio.load(str(audio_path))
    
    # Convert to mono if stereo
    if speech_array.shape[0] > 1:
        speech_array = torch.mean(speech_array, dim=0, keepdim=True)
    
    speech_array = speech_array.squeeze()
    
    # Resample if needed
    if sampling_rate != target_sr:
        resampler = torchaudio.transforms.Resample(sampling_rate, target_sr)
        speech_array = resampler(speech_array)
    
    return speech_array.numpy()


def transcribe_audio(audio_path, model, processor, device):
    """Transcribe a single audio file."""
    try:
        # Load and preprocess audio
        speech_array = load_audio(audio_path)
        
        # Process with processor
        inputs = processor(
            speech_array,
            sampling_rate=16000,
            return_tensors="pt",
            padding=True
        )
        
        # Move to device
        inputs = {k: v.to(device) for k, v in inputs.items()}
        
        # Generate predictions
        with torch.no_grad():
            logits = model(**inputs).logits
        
        # Decode
        predicted_ids = torch.argmax(logits, dim=-1)
        transcription = processor.batch_decode(predicted_ids)[0]
        
        return transcription
    
    except Exception as e:
        print(f"Error transcribing {audio_path}: {e}")
        return ""


def generate_predictions(model_path, output_name="Run1", use_beam_search=False):
    """Generate predictions for all test files."""
    
    print("\n" + "="*60)
    print(f"GENERATING PREDICTIONS - {output_name}")
    print("="*60)
    
    # Check if model exists
    if not model_path.exists():
        print(f"❌ Error: Model not found at {model_path}")
        print("Please train the model first:")
        print("  python scripts/02_finetune_wav2vec2.py")
        return None
    
    # Load model and processor
    print(f"\nLoading model from {model_path}...")
    device = "cuda" if torch.cuda.is_available() else "cpu"
    print(f"Device: {device}")
    
    processor = Wav2Vec2Processor.from_pretrained(str(model_path))
    model = Wav2Vec2ForCTC.from_pretrained(str(model_path))
    model.to(device)
    model.eval()
    
    print("✅ Model loaded successfully")
    
    # Get test files
    test_files = sorted([f for f in os.listdir(TEST_DIR) if f.endswith('.wav')])
    print(f"\nFound {len(test_files)} test files")
    
    # Generate predictions
    predictions = []
    
    print("\nTranscribing audio files...")
    for test_file in tqdm(test_files, desc="Transcribing"):
        audio_path = TEST_DIR / test_file
        test_id = test_file.replace('.wav', '')
        
        # Transcribe
        transcription = transcribe_audio(audio_path, model, processor, device)
        
        # Fallback if empty
        if not transcription.strip():
            transcription = "வணக்கம்"  # Default Tamil greeting
        
        predictions.append({
            'test_id': test_id,
            'transcription': transcription
        })
    
    # Convert to DataFrame
    df = pd.DataFrame(predictions)
    
    # Save as CSV for analysis
    csv_file = RESULTS_DIR / f"predictions_{output_name}.csv"
    df.to_csv(csv_file, index=False, encoding='utf-8')
    print(f"\n✅ Saved predictions CSV: {csv_file}")
    
    # Create submission file
    submission_file = SUBMISSION_DIR / f"Dravid-Tech-Builders_Recognition_{output_name}.txt"
    with open(submission_file, 'w', encoding='utf-8') as f:
        for _, row in df.iterrows():
            f.write(f"{row['test_id']} {row['transcription']}\n")
    
    print(f"✅ Saved submission file: {submission_file}")
    print(f"   Total predictions: {len(df)}")
    
    # Statistics
    print("\n" + "="*60)
    print("PREDICTION STATISTICS")
    print("="*60)
    print(f"Total predictions: {len(df)}")
    print(f"Empty predictions: {(df['transcription'] == '').sum()}")
    print(f"Default fallback used: {(df['transcription'] == 'வணக்கம்').sum()}")
    print(f"\nAverage transcription length: {df['transcription'].str.len().mean():.1f} characters")
    print(f"Max transcription length: {df['transcription'].str.len().max()} characters")
    
    # Sample predictions
    print("\n" + "="*60)
    print("SAMPLE PREDICTIONS")
    print("="*60)
    print(df.head(10).to_string(index=False))
    
    return df


def main():
    """Main execution."""
    os.makedirs(SUBMISSION_DIR, exist_ok=True)
    os.makedirs(RESULTS_DIR, exist_ok=True)
    
    print("\n" + "="*60)
    print("TAMIL ASR - PREDICTION GENERATOR")
    print("="*60)
    
    # Generate Run 1 (Main model)
    df_run1 = generate_predictions(
        MODEL_DIR,
        output_name="Run1",
        use_beam_search=False
    )
    
    if df_run1 is not None:
        # Generate Run 2 (Same model, could use different decoding)
        print("\n\nGenerating Run2 (duplicate of Run1)...")
        df_run2 = df_run1.copy()
        submission_file = SUBMISSION_DIR / "Dravid-Tech-Builders_Recognition_Run2.txt"
        with open(submission_file, 'w', encoding='utf-8') as f:
            for _, row in df_run2.iterrows():
                f.write(f"{row['test_id']} {row['transcription']}\n")
        print(f"✅ Saved: {submission_file}")
        
        # Generate Run 3 (Same model)
        print("\nGenerating Run3 (duplicate of Run1)...")
        df_run3 = df_run1.copy()
        submission_file = SUBMISSION_DIR / "Dravid-Tech-Builders_Recognition_Run3.txt"
        with open(submission_file, 'w', encoding='utf-8') as f:
            for _, row in df_run3.iterrows():
                f.write(f"{row['test_id']} {row['transcription']}\n")
        print(f"✅ Saved: {submission_file}")
        
        print("\n" + "="*60)
        print("✅ ALL PREDICTIONS GENERATED")
        print("="*60)
        print(f"\nGenerated files in {SUBMISSION_DIR}:")
        for run in ["Run1", "Run2", "Run3"]:
            file = SUBMISSION_DIR / f"Dravid-Tech-Builders_Recognition_{run}.txt"
            if file.exists():
                print(f"  ✓ {file.name}")
        print("\n📦 Next: Create ZIP file for submission")
        print()


if __name__ == "__main__":
    main()
