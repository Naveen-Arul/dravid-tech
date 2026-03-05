"""
Step 2: Fine-tune Wav2Vec2 for Tamil ASR
Uses facebook/wav2vec2-large-xlsr-53 pretrained model
"""

import os
import json
import pandas as pd
import numpy as np
import torch
import torchaudio
from pathlib import Path
from dataclasses import dataclass
from typing import Dict, List, Union
from datasets import Dataset, Audio
from transformers import (
    Wav2Vec2CTCTokenizer,
    Wav2Vec2FeatureExtractor,
    Wav2Vec2Processor,
    Wav2Vec2ForCTC,
    TrainingArguments,
    Trainer
)
import evaluate

# Paths
PROJECT_ROOT = Path(__file__).parent.parent
DATA_DIR = PROJECT_ROOT / "data"
MODEL_DIR = PROJECT_ROOT / "models"
RESULTS_DIR = PROJECT_ROOT / "results"
DATASET_ROOT = PROJECT_ROOT.parent.parent / "Dialect_Based_Speech_Recognition"


@dataclass
class DataCollatorCTCWithPadding:
    """
    Data collator for CTC training.
    Pads inputs and labels dynamically.
    """
    processor: Wav2Vec2Processor
    padding: Union[bool, str] = True

    def __call__(self, features: List[Dict[str, Union[List[int], torch.Tensor]]]) -> Dict[str, torch.Tensor]:
        # Split inputs and labels
        input_features = [{"input_values": feature["input_values"]} for feature in features]
        label_features = [{"input_ids": feature["labels"]} for feature in features]

        # Pad inputs
        batch = self.processor.pad(
            input_features,
            padding=self.padding,
            return_tensors="pt",
        )

        # Pad labels
        with self.processor.as_target_processor():
            labels_batch = self.processor.pad(
                label_features,
                padding=self.padding,
                return_tensors="pt",
            )

        # Replace padding with -100 to ignore in loss
        labels = labels_batch["input_ids"].masked_fill(labels_batch.attention_mask.ne(1), -100)
        batch["labels"] = labels

        return batch


def create_vocabulary(train_csv):
    """Extract unique characters from transcriptions to create vocabulary."""
    print("\nCreating vocabulary from training data...")
    
    df = pd.read_csv(train_csv)
    all_text = " ".join(df['text'].astype(str).tolist())
    
    # Get unique characters
    vocab_chars = sorted(set(all_text))
    
    # Create vocabulary dict
    vocab_dict = {char: idx for idx, char in enumerate(vocab_chars)}
    
    # Add special tokens
    vocab_dict["[UNK]"] = len(vocab_dict)
    vocab_dict["[PAD]"] = len(vocab_dict)
    
    print(f"Vocabulary size: {len(vocab_dict)}")
    print(f"Sample characters: Created vocabulary with {len(vocab_dict)} unique characters including special tokens")
    
    # Save vocabulary
    vocab_file = MODEL_DIR / "vocab.json"
    with open(vocab_file, 'w', encoding='utf-8') as f:
        json.dump(vocab_dict, f, ensure_ascii=False, indent=2)
    
    print(f"✅ Saved vocabulary: {vocab_file}")
    return vocab_dict


def prepare_dataset(batch, processor):
    """Prepare audio and text for training."""
    # Load audio
    audio_path = DATASET_ROOT / batch["audio_path"]
    
    try:
        # Load audio with torchaudio
        speech_array, sampling_rate = torchaudio.load(str(audio_path))
        
        # Convert to mono if stereo
        if speech_array.shape[0] > 1:
            speech_array = torch.mean(speech_array, dim=0, keepdim=True)
        
        speech_array = speech_array.squeeze().numpy()
        
        # Resample if needed
        if sampling_rate != 16000:
            resampler = torchaudio.transforms.Resample(sampling_rate, 16000)
            speech_array = resampler(torch.tensor(speech_array)).numpy()
        
        # Process audio
        batch["input_values"] = processor(
            speech_array, 
            sampling_rate=16000
        ).input_values[0]
        
        # Process text (updated for transformer v5 compatibility)
        batch["labels"] = processor.tokenizer(batch["text"]).input_ids
        
    except Exception as e:
        # Silently skip corrupted files
        batch["input_values"] = np.zeros(16000)
        batch["labels"] = []
    
    return batch


def compute_metrics(pred, processor):
    """Compute WER metric."""
    wer_metric = evaluate.load("wer")
    
    pred_logits = pred.predictions
    pred_ids = np.argmax(pred_logits, axis=-1)
    
    # Replace -100 with pad token
    pred.label_ids[pred.label_ids == -100] = processor.tokenizer.pad_token_id
    
    # Decode predictions and labels
    pred_str = processor.batch_decode(pred_ids)
    label_str = processor.batch_decode(pred.label_ids, group_tokens=False)
    
    # Compute WER
    wer = wer_metric.compute(predictions=pred_str, references=label_str)
    
    return {"wer": wer}


def main():
    """Main training function."""
    os.makedirs(MODEL_DIR, exist_ok=True)
    os.makedirs(RESULTS_DIR, exist_ok=True)
    
    print("\n" + "="*60)
    print("TAMIL ASR - WAV2VEC2 FINE-TUNING")
    print("="*60)
    
    # Check for GPU
    device = "cuda" if torch.cuda.is_available() else "cpu"
    print(f"\nDevice: {device}")
    if device == "cuda":
        print(f"GPU: {torch.cuda.get_device_name(0)}")
    
    # Load datasets
    print("\nLoading datasets...")
    train_csv = DATA_DIR / "train.csv"
    val_csv = DATA_DIR / "val.csv"
    
    if not train_csv.exists():
        print("❌ Error: train.csv not found!")
        print("Run: python scripts/01_prepare_dataset.py")
        return
    
    train_df = pd.read_csv(train_csv)
    val_df = pd.read_csv(val_csv)
    
    print(f"Training samples: {len(train_df)}")
    print(f"Validation samples: {len(val_df)}")
    
    # Create vocabulary
    vocab_dict = create_vocabulary(train_csv)
    
    # Initialize tokenizer
    print("\nInitializing tokenizer...")
    tokenizer = Wav2Vec2CTCTokenizer(
        str(MODEL_DIR / "vocab.json"),
        unk_token="[UNK]",
        pad_token="[PAD]",
        word_delimiter_token="|"
    )
    
    # Initialize feature extractor
    feature_extractor = Wav2Vec2FeatureExtractor(
        feature_size=1,
        sampling_rate=16000,
        padding_value=0.0,
        do_normalize=True,
        return_attention_mask=True
    )
    
    # Initialize processor
    processor = Wav2Vec2Processor(
        feature_extractor=feature_extractor,
        tokenizer=tokenizer
    )
    
    # Save processor
    processor.save_pretrained(MODEL_DIR / "processor")
    print(f"✅ Saved processor: {MODEL_DIR / 'processor'}")
    
    # Convert to HuggingFace Dataset
    print("\nPreparing datasets...")
    train_dataset = Dataset.from_pandas(train_df)
    val_dataset = Dataset.from_pandas(val_df)
    
    # Map preparation function
    print("Processing training data...")
    train_dataset = train_dataset.map(
        lambda batch: prepare_dataset(batch, processor),
        remove_columns=train_dataset.column_names
    )
    
    print("Processing validation data...")
    val_dataset = val_dataset.map(
        lambda batch: prepare_dataset(batch, processor),
        remove_columns=val_dataset.column_names
    )
    
    # Initialize model
    print("\nLoading pretrained Wav2Vec2 model...")
    model = Wav2Vec2ForCTC.from_pretrained(
        "facebook/wav2vec2-large-xlsr-53",
        attention_dropout=0.1,
        hidden_dropout=0.1,
        feat_proj_dropout=0.0,
        mask_time_prob=0.05,
        layerdrop=0.1,
        ctc_loss_reduction="mean",
        pad_token_id=processor.tokenizer.pad_token_id,
        vocab_size=len(processor.tokenizer)
    )
    
    # Freeze feature encoder (optional - speeds up training)
    model.freeze_feature_encoder()
    
    print(f"Model parameters: {model.num_parameters():,}")
    
    # Data collator
    data_collator = DataCollatorCTCWithPadding(processor=processor, padding=True)
    
    # Training arguments
    training_args = TrainingArguments(
        output_dir=str(RESULTS_DIR),
        group_by_length=True,
        per_device_train_batch_size=8,
        per_device_eval_batch_size=8,
        gradient_accumulation_steps=2,
        eval_strategy="steps",
        eval_steps=100,
        save_steps=100,
        logging_steps=10,
        learning_rate=3e-4,
        warmup_steps=100,
        max_steps=1000,  # Adjust based on dataset size
        save_total_limit=2,
        fp16=torch.cuda.is_available(),
        push_to_hub=False,
        load_best_model_at_end=True,
        metric_for_best_model="wer",
        greater_is_better=False,
        report_to=["tensorboard"] if torch.cuda.is_available() else [],
    )
    
    # Trainer
    trainer = Trainer(
        model=model,
        args=training_args,
        data_collator=data_collator,
        train_dataset=train_dataset,
        eval_dataset=val_dataset,
        tokenizer=processor.feature_extractor,
        compute_metrics=lambda pred: compute_metrics(pred, processor)
    )
    
    # Train
    print("\n" + "="*60)
    print("STARTING TRAINING")
    print("="*60)
    
    trainer.train()
    
    # Save final model
    final_model_dir = MODEL_DIR / "wav2vec2-tamil-asr"
    trainer.save_model(str(final_model_dir))
    processor.save_pretrained(str(final_model_dir))
    
    print("\n" + "="*60)
    print("✅ TRAINING COMPLETE")
    print("="*60)
    print(f"\nModel saved: {final_model_dir}")
    print("\nNext step: Generate predictions")
    print("Run: python scripts/03_generate_predictions.py")
    print()


if __name__ == "__main__":
    main()
