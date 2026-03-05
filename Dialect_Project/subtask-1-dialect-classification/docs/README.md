# Tamil Dialect Classification - Phase 1

## Objective
Develop a baseline dialect classifier for Tamil speech recognition dataset covering 4 dialects:
- Central Dialect (Thanjavur - THA)
- Northern Dialect (Chennai - CH)
- Southern Dialect (Madurai - S)
- Western Dialect (Coimbatore - KG)

## Project Structure
```
Dialect_Project/
├── data/                  # Metadata files
├── scripts/              # Python scripts
├── features/             # Extracted MFCC features
├── models/               # Trained models
├── results/              # Evaluation results
├── processed_audio/      # Preprocessed audio files
└── README.md
```

## Phase 1 Deliverables
- ✅ train_metadata.csv
- ✅ Preprocessed audio
- ✅ MFCC features (X.npy, y.npy)
- ✅ Baseline classifier (SVM/Random Forest)
- ✅ Macro-F1 score
- ✅ Confusion matrix

## Requirements
```
numpy
pandas
librosa
soundfile
scipy
scikit-learn
matplotlib
tqdm
```

## Installation
```bash
pip install numpy pandas librosa soundfile scipy scikit-learn matplotlib tqdm
```

## Usage

### Step 1: Generate Metadata
```bash
python scripts/01_generate_metadata.py
```

### Step 2: Sanity Check
```bash
python scripts/02_sanity_check.py
```

### Step 3: Preprocess Audio
```bash
python scripts/03_preprocess_audio.py
```

### Step 4: Extract Features
```bash
python scripts/04_extract_features.py
```

### Step 5: Train Classifier
```bash
python scripts/05_train_classifier.py
```

### Run All Steps (Pipeline)
```bash
python scripts/run_pipeline.py
```

## Evaluation Metrics
- Macro Precision
- Macro Recall
- Macro F1-Score
- Confusion Matrix

## Notes
- Phase 1 focuses on dialect classification only (NO ASR)
- Using classical ML baseline (SVM/Random Forest)
- MFCC features with mean and standard deviation
- Speaker-independent evaluation split
