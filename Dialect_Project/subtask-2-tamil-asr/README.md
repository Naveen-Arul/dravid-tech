# Subtask 2: Tamil Automatic Speech Recognition (ASR)

**Status:** ✅ Ready for Training  
**Model:** Wav2Vec2 XLSR-53 (Facebook)  
**Task:** Audio → Tamil Text Transcription

---

## 🎯 Objective

Develop an ASR system to transcribe Tamil dialect speech into text using transfer learning with pretrained Wav2Vec2 model.

**Input:** Audio files (.wav)  
**Output:** Tamil text transcriptions  
**Metric:** WER (Word Error Rate) - lower is better

---

## 📁 Project Structure

```
subtask-2-tamil-asr/
├── scripts/
│   ├── 01_prepare_dataset.py      # Convert raw data to CSV
│   ├── 02_finetune_wav2vec2.py    # Fine-tune Wav2Vec2 model
│   ├── 03_generate_predictions.py # Generate submission files
│   └── run_pipeline.py            # Run complete pipeline
├── data/
│   ├── train.csv                  # Training data (90%)
│   ├── val.csv                    # Validation data (10%)
│   └── train_full.csv             # Full dataset
├── models/
│   ├── vocab.json                 # Tamil character vocabulary
│   ├── processor/                 # Wav2Vec2 processor
│   └── wav2vec2-tamil-asr/        # Fine-tuned model
├── results/
│   └── predictions_*.csv          # Prediction outputs
├── requirements.txt               # Python dependencies
└── README.md                      # This file
```

---

## 🚀 Quick Start

### 1. Install Dependencies

```bash
cd subtask-2-tamil-asr
pip install -r requirements.txt
```

### 2. Run Complete Pipeline

```bash
# Option A: Run everything at once
python scripts/run_pipeline.py

# Option B: Run step by step
python scripts/01_prepare_dataset.py
python scripts/02_finetune_wav2vec2.py
python scripts/03_generate_predictions.py
```

---

## 📖 Detailed Steps

### Step 1: Prepare Dataset

**Script:** `01_prepare_dataset.py`

Converts raw dataset into CSV format required for Wav2Vec2:

```python
# Output format
audio_path, text, dialect, speaker_id
Train/Central_Dialect/SP1_THA_audio/SP1_THA_F_1.wav, அவன் வீட்டுல இருக்கான், Central, SP1_THA
```

**What it does:**
- Parses all speaker text files
- Maps audio files to transcriptions
- Creates train/val split (90/10)
- Maintains dialect balance

**Output:**
- `data/train.csv` - Training set
- `data/val.csv` - Validation set
- `data/train_full.csv` - Complete dataset

---

### Step 2: Fine-tune Wav2Vec2

**Script:** `02_finetune_wav2vec2.py`

Fine-tunes `facebook/wav2vec2-large-xlsr-53` on Tamil data.

**Training Process:**

1. **Create Vocabulary**
   - Extract unique Tamil characters from training data
   - Add special tokens: `[UNK]`, `[PAD]`
   - Save as `vocab.json`

2. **Load Pretrained Model**
   - Download wav2vec2-large-xlsr-53 (1.2B parameters)
   - Multilingual model trained on 53 languages
   - Includes some Tamil data from CommonVoice

3. **Fine-tune with CTC Loss**
   - Freeze feature encoder (optional)
   - Train CTC head for Tamil character prediction
   - Use WER (Word Error Rate) for validation

4. **Save Best Model**
   - Monitor validation WER
   - Save best checkpoint
   - Save processor for inference

**Training Parameters:**
```python
batch_size = 8
gradient_accumulation = 2
learning_rate = 3e-4
max_steps = 1000
warmup_steps = 100
fp16 = True (if GPU available)
```

**Expected Results:**
- Training time: ~2-3 hours (GPU) / ~10-12 hours (CPU)
- Expected WER: 30-50% (competitive for low-resource ASR)

---

### Step 3: Generate Predictions

**Script:** `03_generate_predictions.py`

Transcribes all 579 test audio files.

**Process:**
1. Load fine-tuned model
2. For each test file:
   - Load audio (16kHz, mono)
   - Extract features with processor
   - Run model inference
   - Decode to Tamil text
3. Create submission files

**Output Files:**
```
Dravid-Tech-Builders_Recognition_Run1.txt
Dravid-Tech-Builders_Recognition_Run2.txt
Dravid-Tech-Builders_Recognition_Run3.txt
```

**Submission Format:**
```
test_0001 கலாச வரவ சல்க எேரிகேச
test_0002 நன்து்கரக கடி்பராக
...
test_0579 என்ன வாமமாசு்குட்டு
```

---

## 🧠 Model Architecture

### Wav2Vec2 Pipeline

```
Audio Waveform (16kHz)
    ↓
Feature Encoder (CNN)
    ↓
Contextualized Representations (Transformer)
    ↓
CTC Head (Linear + Softmax)
    ↓
Tamil Character Predictions
    ↓
Decoding (Greedy/Beam Search)
    ↓
Tamil Text Output
```

### Why Wav2Vec2?

✅ **Advantages:**
- Pretrained on 50k+ hours multilingual speech
- Self-supervised learning (no labels needed for pretraining)
- State-of-the-art for low-resource languages
- No manual feature engineering (learns from raw audio)
- Handles Tamil dialect variations well

❌ **Alternatives Considered:**
- DeepSpeech2: Outdated, requires more data
- Whisper: Too large, requires massive compute
- Custom LSTM-CTC: Poor performance on low-resource data

---

## 📊 Evaluation Metrics

### Primary Metric: WER (Word Error Rate)

```
WER = (Substitutions + Insertions + Deletions) / Total Words
```

**Example:**
```
Reference:  நான் வீட்டுக்கு போகிறேன்
Prediction: நான் வீட்டு போகிறேன்

WER = (0 + 0 + 1) / 3 = 33.3%
```

Lower WER = Better performance

**Target WER:**
- Excellent: < 20%
- Good: 20-40%
- Acceptable: 40-60%
- Needs improvement: > 60%

---

## 🔧 Troubleshooting

### Issue: Out of Memory During Training

**Solution:**
```python
# Reduce batch size in 02_finetune_wav2vec2.py
per_device_train_batch_size=4  # Default: 8
gradient_accumulation_steps=4  # Default: 2
```

### Issue: Slow Training on CPU

**Solution:**
```python
# Use smaller model variant
model_name = "facebook/wav2vec2-base-960h"  # Instead of large-xlsr-53

# Or reduce max_steps
max_steps=500  # Default: 1000
```

### Issue: Model Predictions are Empty

**Solution:**
- Check vocabulary includes all Tamil characters
- Verify audio files are 16kHz mono
- Ensure model completed training (check `results/` folder)

---

## 💡 Advanced Usage

### Custom Decoding Strategies

**Greedy Decoding (Default):**
```python
predicted_ids = torch.argmax(logits, dim=-1)
transcription = processor.batch_decode(predicted_ids)[0]
```

**Beam Search Decoding (Better accuracy):**
```python
# Requires installing pyctcdecode
from transformers import Wav2Vec2ProcessorWithLM

processor = Wav2Vec2ProcessorWithLM.from_pretrained(model_path)
transcription = processor.batch_decode(logits.numpy()).text[0]
```

### Multiple Training Runs

Create different models for Run1/Run2/Run3:

```bash
# Run 1: Standard training
python scripts/02_finetune_wav2vec2.py

# Run 2: Different hyperparameters
# Edit script: learning_rate=1e-4, max_steps=1500

# Run 3: Include data augmentation
# Add SpecAugment, time stretching, etc.
```

---

## 📈 Expected Results

**Dataset Statistics:**
- Training samples: ~4,620 (90%)
- Validation samples: ~514 (10%)
- Test samples: 579

**Model Performance (Estimated):**
- Training WER: 25-35%
- Validation WER: 30-45%
- Test performance: To be evaluated by competition

**Comparison with Baselines:**
| Approach | WER | Training Time |
|----------|-----|---------------|
| Wav2Vec2 (this) | 30-45% | 2-3 hours |
| DeepSpeech2 | 50-70% | 8-10 hours |
| Custom LSTM-CTC | 60-80% | 12-15 hours |

---

## 🎓 Key Concepts

### Transfer Learning
- Use knowledge from 50k hours → Apply to 9 hours Tamil data
- Much better than training from scratch

### CTC (Connectionist Temporal Classification)
- Aligns variable-length audio to variable-length text
- No forced alignment needed
- Handles insertions/deletions automatically

### Feature Encoder Freezing
- Speeds up training by 2x
- Prevents overfitting on small dataset
- Only trains CTC head (last layer)

---

## 📚 References

1. **Wav2Vec2 Paper:** [wav2vec 2.0: A Framework for Self-Supervised Learning of Speech Representations](https://arxiv.org/abs/2006.11477)
2. **XLSR-53 Paper:** [Unsupervised Cross-Lingual Representation Learning for Speech Recognition](https://arxiv.org/abs/2006.13979)
3. **HuggingFace Guide:** [Fine-tuning Wav2Vec2](https://huggingface.co/docs/transformers/model_doc/wav2vec2)
4. **CTC Loss:** [Connectionist Temporal Classification](http://www.cs.toronto.edu/~graves/icml_2006.pdf)

---

## ✅ Checklist Before Submission

- [ ] Dataset prepared (train.csv, val.csv exist)
- [ ] Model trained successfully
- [ ] Validation WER < 60%
- [ ] All 579 predictions generated
- [ ] Submission files have correct format:
  - [ ] Exactly 579 lines
  - [ ] Format: `test_id text`
  - [ ] UTF-8 encoding
  - [ ] No empty predictions
- [ ] Files created:
  - [ ] Recognition_Run1.txt
  - [ ] Recognition_Run2.txt
  - [ ] Recognition_Run3.txt

---

## 🤝 Support

For issues or questions:
1. Check troubleshooting section above
2. Review script comments
3. Check HuggingFace documentation
4. Verify GPU/CPU requirements

---

**Last Updated:** February 13, 2026  
**Team:** Dravid-Tech-Builders
