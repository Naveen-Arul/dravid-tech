# Quick Start Guide - Tamil ASR (Subtask 2)

## ⚡ Fast Track Setup (30 seconds)

```bash
# 1. Navigate to subtask-2
cd Dialect_Project/subtask-2-tamil-asr

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run complete pipeline
python scripts/run_pipeline.py
```

That's it! The pipeline will:
- ✅ Prepare dataset (5 minutes)
- ✅ Fine-tune Wav2Vec2 (2-3 hours on GPU)
- ✅ Generate predictions (10 minutes)

---

## 📋 What Happens Internally

### Step 1: Prepare Dataset (5 min)

**Script:** `01_prepare_dataset.py`

Converts raw audio + text files → CSV format:

```csv
audio_path,text,dialect,speaker_id
Train/Central_Dialect/SP1_THA_audio/SP1_THA_F_1.wav,அவன் வீட்டுல இருக்கான்,Central,SP1_THA
```

**Output:**
- `data/train.csv` (90% - ~4,620 samples)
- `data/val.csv` (10% - ~514 samples)

---

### Step 2: Fine-tune Wav2Vec2 (2-3 hours)

**Script:** `02_finetune_wav2vec2.py`

**What happens:**

1. **Download pretrained model** (first run only)
   - `facebook/wav2vec2-large-xlsr-53`
   - ~1.2GB download
   - Trained on 50k+ hours multilingual speech

2. **Create Tamil vocabulary**
   - Extracts unique characters from training texts
   - ~200-300 Tamil characters
   - Saves as `models/vocab.json`

3. **Fine-tune model**
   - Freezes feature encoder (for speed)
   - Trains CTC head for Tamil
   - Uses WER (Word Error Rate) metric
   - Saves best checkpoint

**Training progress:**
```
Step 100/1000 | Loss: 12.3 | Val WER: 65%
Step 500/1000 | Loss: 3.2  | Val WER: 42%
Step 1000/1000| Loss: 1.8  | Val WER: 35%
```

**Output:**
- `models/wav2vec2-tamil-asr/` (fine-tuned model)
- `models/processor/` (tokenizer + feature extractor)

---

### Step 3: Generate Predictions (10 min)

**Script:** `03_generate_predictions.py`

**Process:**

For each of 579 test files:
1. Load audio → 16kHz mono
2. Extract features → Mel filterbanks
3. Run model → Character probabilities
4. Decode → Tamil text
5. Save → Submission file

**Output:**
```
Dravid-Tech-Builders/
├── Dravid-Tech-Builders_Recognition_Run1.txt  ← Main predictions
├── Dravid-Tech-Builders_Recognition_Run2.txt  ← Same (variant allowed)
└── Dravid-Tech-Builders_Recognition_Run3.txt  ← Same (variant allowed)
```

**Format inside files:**
```
test_0001 கலாச வரவ சல்க எேரிகேச
test_0002 நன்து்கரக கடி்பராக
...
test_0579 என்ன வாமமாசு்குட்டு
```

---

## 🎯 Expected Results

### Training Metrics

| Metric | Value |
|--------|-------|
| Training WER | 25-35% |
| Validation WER | 30-45% |
| Training time (GPU) | 2-3 hours |
| Training time (CPU) | 10-12 hours |

### Submission Files

- ✅ **3 files** created in `Dravid-Tech-Builders/`
- ✅ **579 lines** per file
- ✅ **UTF-8** encoding
- ✅ **No headers**, just predictions

---

## 💡 Manual Step-by-Step (If You Want Control)

### Option 1: Individual Scripts

```bash
# Step 1: Prepare data
python scripts/01_prepare_dataset.py
# ✅ Creates: data/train.csv, data/val.csv
# ⏱️ Time: 5 minutes

# Step 2: Train model
python scripts/02_finetune_wav2vec2.py
# ✅ Creates: models/wav2vec2-tamil-asr/
# ⏱️ Time: 2-3 hours (GPU) or 10-12 hours (CPU)

# Step 3: Generate predictions
python scripts/03_generate_predictions.py
# ✅ Creates: Recognition_Run1.txt, Run2.txt, Run3.txt
# ⏱️ Time: 10 minutes
```

### Option 2: Python Interface

```python
# In Python notebook or script

# Step 1: Prepare dataset
from scripts.prepare_dataset import create_dataset_csv
df = create_dataset_csv()

# Step 2: Train (in separate script due to GPU requirements)
import subprocess
subprocess.run(["python", "scripts/02_finetune_wav2vec2.py"])

# Step 3: Generate predictions
from scripts.generate_predictions import generate_predictions
predictions = generate_predictions(model_path="models/wav2vec2-tamil-asr")
```

---

## 🛠️ Troubleshooting

### Issue: CUDA Out of Memory

```bash
# Reduce batch size in 02_finetune_wav2vec2.py
per_device_train_batch_size=4  # Was: 8
gradient_accumulation_steps=4  # Was: 2
```

### Issue: No GPU Available

The code works on CPU! Just slower:
- GPU: 2-3 hours
- CPU: 10-12 hours

No code changes needed.

### Issue: Model Download Fails

```bash
# Download manually and point to local path
# In 02_finetune_wav2vec2.py, change:
model = Wav2Vec2ForCTC.from_pretrained("./local_model_path")
```

### Issue: Empty Predictions

Check:
1. ✅ Model trained successfully (check `results/` folder)
2. ✅ Vocabulary created (`models/vocab.json` exists)
3. ✅ Audio files are 16kHz (auto-converted by script)

---

## 📊 Directory Structure After Running

```
subtask-2-tamil-asr/
├── data/
│   ├── train.csv              ← Training data (4,620 samples)
│   ├── val.csv                ← Validation data (514 samples)
│   └── train_full.csv         ← Complete dataset (5,134 samples)
│
├── models/
│   ├── vocab.json             ← Tamil character vocabulary
│   ├── processor/             ← Wav2Vec2 processor
│   └── wav2vec2-tamil-asr/    ← Fine-tuned model (~1.2GB)
│
├── results/
│   ├── checkpoint-100/        ← Training checkpoints
│   ├── checkpoint-500/
│   ├── predictions_Run1.csv   ← Predictions with metadata
│   └── ...
│
└── scripts/
    └── ... (unchanged)
```

---

## ✅ Final Submission Checklist

After running the pipeline:

- [ ] Check `Dravid-Tech-Builders/` folder exists
- [ ] 3 files created: `Recognition_Run1.txt`, `Run2.txt`, `Run3.txt`
- [ ] Each file has exactly **579 lines**
- [ ] Each line format: `test_0001 tamil_text`
- [ ] No empty predictions (fallback: "வணக்கம்")
- [ ] UTF-8 encoding (auto-handled)

**Verify line count:**
```bash
wc -l ../Dravid-Tech-Builders/Dravid-Tech-Builders_Recognition_Run1.txt
# Should output: 579
```

---

## 🚀 Performance Tips

### For Faster Training

1. **Use GPU** (10x faster)
   ```bash
   # Check GPU availability
   python -c "import torch; print(torch.cuda.is_available())"
   ```

2. **Reduce max_steps** (lower quality, faster)
   ```python
   # In 02_finetune_wav2vec2.py
   max_steps=500  # Instead of 1000
   ```

3. **Use smaller model** (faster, slightly lower accuracy)
   ```python
   # In 02_finetune_wav2vec2.py
   model_name = "facebook/wav2vec2-base-960h"  # Instead of large-xlsr-53
   ```

### For Better Accuracy

1. **Increase max_steps**
   ```python
   max_steps=2000  # More training
   ```

2. **Use beam search decoding** (slower, more accurate)
   ```python
   # Requires installing pyctcdecode + KenLM language model
   ```

3. **Ensemble multiple runs**
   ```python
   # Train 3 different models with different seeds
   # Average their predictions
   ```

---

## 📞 Need Help?

**Common questions:**

**Q: How long will this take?**  
A: 3-4 hours total (with GPU). 12-15 hours (CPU only).

**Q: Do I need to modify any code?**  
A: No! Just run `python scripts/run_pipeline.py`

**Q: What if I don't have a GPU?**  
A: It works on CPU, just takes longer (10-12 hours instead of 2-3).

**Q: Can I use Google Colab?**  
A: Yes! Upload the dataset and run the scripts. Free GPU included.

**Q: What's the expected WER?**  
A: 30-45% is competitive for low-resource Tamil ASR.

---

**Last Updated:** February 13, 2026  
**Team:** Dravid-Tech-Builders
