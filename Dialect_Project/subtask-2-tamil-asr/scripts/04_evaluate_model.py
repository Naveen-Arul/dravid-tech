"""
Evaluate Model Performance on Validation Set
Computes WER (Word Error Rate) and other metrics.
"""

import os
import torch
import pandas as pd
import numpy as np
from pathlib import Path
from tqdm import tqdm
from transformers import Wav2Vec2ForCTC, Wav2Vec2Processor
import torchaudio
import evaluate

# Paths
PROJECT_ROOT = Path(__file__).parent.parent
MODEL_DIR = PROJECT_ROOT / "models" / "wav2vec2-tamil-asr"
DATA_DIR = PROJECT_ROOT / "data"
DATASET_ROOT = PROJECT_ROOT.parent.parent / "Dialect_Based_Speech_Recognition"


def load_audio(audio_path, target_sr=16000):
    """Load and preprocess audio file."""
    speech_array, sampling_rate = torchaudio.load(str(audio_path))
    
    if speech_array.shape[0] > 1:
        speech_array = torch.mean(speech_array, dim=0, keepdim=True)
    
    speech_array = speech_array.squeeze()
    
    if sampling_rate != target_sr:
        resampler = torchaudio.transforms.Resample(sampling_rate, target_sr)
        speech_array = resampler(speech_array)
    
    return speech_array.numpy()


def transcribe_audio(audio_path, model, processor, device):
    """Transcribe a single audio file."""
    try:
        speech_array = load_audio(audio_path)
        
        inputs = processor(
            speech_array,
            sampling_rate=16000,
            return_tensors="pt",
            padding=True
        )
        
        inputs = {k: v.to(device) for k, v in inputs.items()}
        
        with torch.no_grad():
            logits = model(**inputs).logits
        
        predicted_ids = torch.argmax(logits, dim=-1)
        transcription = processor.batch_decode(predicted_ids)[0]
        
        return transcription
    
    except Exception as e:
        print(f"Error: {e}")
        return ""


def evaluate_model():
    """Evaluate model on validation set."""
    
    print("\n" + "="*60)
    print("MODEL EVALUATION")
    print("="*60)
    
    # Check if model exists
    if not MODEL_DIR.exists():
        print(f"❌ Model not found: {MODEL_DIR}")
        print("Please train the model first:")
        print("  python scripts/02_finetune_wav2vec2.py")
        return
    
    # Load model
    print("\nLoading model...")
    device = "cuda" if torch.cuda.is_available() else "cpu"
    print(f"Device: {device}")
    
    processor = Wav2Vec2Processor.from_pretrained(str(MODEL_DIR))
    model = Wav2Vec2ForCTC.from_pretrained(str(MODEL_DIR))
    model.to(device)
    model.eval()
    
    # Load validation data
    val_csv = DATA_DIR / "val.csv"
    if not val_csv.exists():
        print(f"❌ Validation data not found: {val_csv}")
        return
    
    val_df = pd.read_csv(val_csv)
    print(f"\nValidation samples: {len(val_df)}")
    
    # Initialize WER metric
    wer_metric = evaluate.load("wer")
    
    # Evaluate
    predictions = []
    references = []
    
    print("\nEvaluating...")
    for idx, row in tqdm(val_df.iterrows(), total=len(val_df), desc="Transcribing"):
        audio_path = DATASET_ROOT / row['audio_path']
        reference = row['text']
        
        # Transcribe
        prediction = transcribe_audio(audio_path, model, processor, device)
        
        predictions.append(prediction)
        references.append(reference)
    
    # Compute WER
    wer = wer_metric.compute(predictions=predictions, references=references)
    
    # Create results DataFrame
    results_df = pd.DataFrame({
        'audio_path': val_df['audio_path'],
        'reference': references,
        'prediction': predictions,
        'correct': [p.strip() == r.strip() for p, r in zip(predictions, references)]
    })
    
    # Save results
    results_file = PROJECT_ROOT / "results" / "validation_results.csv"
    results_df.to_csv(results_file, index=False, encoding='utf-8')
    
    # Print metrics
    print("\n" + "="*60)
    print("EVALUATION RESULTS")
    print("="*60)
    print(f"\nWord Error Rate (WER): {wer*100:.2f}%")
    print(f"Exact Match Accuracy: {results_df['correct'].mean()*100:.2f}%")
    print(f"\nTotal samples: {len(results_df)}")
    print(f"Correct predictions: {results_df['correct'].sum()}")
    print(f"Incorrect predictions: {(~results_df['correct']).sum()}")
    
    # Character-level accuracy
    total_chars = sum(len(r) for r in references)
    print(f"\nTotal characters: {total_chars}")
    print(f"Average reference length: {np.mean([len(r) for r in references]):.1f} chars")
    print(f"Average prediction length: {np.mean([len(p) for p in predictions]):.1f} chars")
    
    # Show examples
    print("\n" + "="*60)
    print("SAMPLE PREDICTIONS")
    print("="*60)
    
    # Show first 5
    print("\nFirst 5 samples:")
    for idx in range(min(5, len(results_df))):
        row = results_df.iloc[idx]
        print(f"\n[{idx+1}]")
        print(f"Reference:  {row['reference']}")
        print(f"Prediction: {row['prediction']}")
        print(f"Match: {'✅' if row['correct'] else '❌'}")
    
    # Show some errors if any
    errors = results_df[~results_df['correct']]
    if len(errors) > 0:
        print("\n" + "="*60)
        print("SAMPLE ERRORS")
        print("="*60)
        for idx in range(min(3, len(errors))):
            row = errors.iloc[idx]
            print(f"\n[Error {idx+1}]")
            print(f"Reference:  {row['reference']}")
            print(f"Prediction: {row['prediction']}")
    
    print(f"\n✅ Results saved: {results_file}")
    print()


def main():
    """Main execution."""
    evaluate_model()


if __name__ == "__main__":
    main()
