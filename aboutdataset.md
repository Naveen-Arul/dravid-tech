# Dialect-Based Speech Recognition Dataset

## Overview
This dataset is designed for **Tamil dialect-based speech recognition** research and development. It contains speech recordings and corresponding transcriptions from four major Tamil dialects spoken across different regions of Tamil Nadu, India.

## Dataset Purpose
- **Primary Goal**: Dialect identification and speech recognition in Tamil language
- **Application Areas**: 
  - Regional dialect classification
  - Automatic speech recognition (ASR) systems
  - Natural language processing for Tamil
  - Sociolinguistic studies

## Dataset Structure

### High-Level Organization
```
Dialect_Based_Speech_Recognition/
├── Train/           # Training data organized by dialect
│   ├── Central_Dialect/
│   ├── Northern_Dialect/
│   ├── Southern_Dialect/
│   └── Western_Dialect/
└── Test/            # Testing data (unlabeled audio files)
```

### Complete Directory Structure

```
Dialect_Based_Speech_Recognition/
│
├── Train/
│   │
│   ├── Central_Dialect/
│   │   ├── SP1_THA_Text.txt
│   │   ├── SP1_THA_audio/
│   │   │   ├── SP1_THA_F_1.wav
│   │   │   ├── SP1_THA_F_2.wav
│   │   │   ├── ...
│   │   │   └── SP1_THA_F_161.wav
│   │   ├── SP2_THA_Text.txt
│   │   ├── SP2_THA_audio/
│   │   │   └── [Audio files for Speaker 2]
│   │   ├── SP3_THA_Text.txt
│   │   ├── SP3_THA_audio/
│   │   ├── SP4_THA_Text.txt
│   │   ├── SP4_THA_audio/
│   │   ├── SP5_THA_Text.txt
│   │   ├── SP5_THA_audio/
│   │   ├── SP6_THA_Text.txt
│   │   ├── SP6_THA_audio/
│   │   ├── SP7_THA_Text.txt
│   │   ├── SP7_THA_audio/
│   │   ├── SP8_THA_Text.txt
│   │   ├── SP8_THA_audio/
│   │   ├── SP9_THA_Text.txt
│   │   ├── SP9_THA_audio/
│   │   ├── SP10_THA_Text.txt
│   │   ├── SP10_THA_audio/
│   │   ├── SP11_THA_Text.txt
│   │   ├── SP11_THA_audio/
│   │   ├── SP12_THA_Text.txt
│   │   ├── SP12_THA_audio/
│   │   ├── SP14_THA_Text.txt
│   │   ├── SP14_THA_audio/
│   │   ├── SP15_THA_Text.txt
│   │   ├── SP15_THA_audio/
│   │   ├── SP16_THA_Text.txt
│   │   ├── SP16_THA_audio/
│   │   ├── SP17_THA_Text.txt
│   │   ├── SP17_THA_audio/
│   │   ├── SP18_THA_Text.txt
│   │   ├── SP18_THA_audio/
│   │   ├── SP19_THA_Text.txt
│   │   ├── SP19_THA_audio/
│   │   ├── SP20_THA_Text.txt
│   │   └── SP20_THA_audio/
│   │       └── [Audio files for Speaker 20]
│   │
│   ├── Northern_Dialect/
│   │   ├── SP1_CH_Text.txt
│   │   ├── SP1_CH_audio/
│   │   │   ├── SP1_CH_M_1.wav
│   │   │   ├── SP1_CH_M_2.wav
│   │   │   ├── ...
│   │   │   └── SP1_CH_M_73.wav
│   │   ├── SP2_CH_Text.txt
│   │   ├── SP2_CH_audio/
│   │   ├── SP3_CH_Text.txt
│   │   ├── SP3_CH_audio/
│   │   ├── SP4_CH_Text.txt
│   │   ├── SP4_CH_audio/
│   │   ├── SP5_CH_Text.txt
│   │   ├── SP5_CH_audio/
│   │   ├── SP6_CH_Text.txt
│   │   ├── SP6_CH_audio/
│   │   ├── SP7_CH_Text.txt
│   │   ├── SP7_CH_audio/
│   │   ├── SP8_CH_Text.txt
│   │   ├── SP8_CH_audio/
│   │   ├── SP10_CH_Text.txt
│   │   ├── SP10_CH_audio/
│   │   ├── SP11_CH_Text.txt
│   │   ├── SP11_CH_audio/
│   │   ├── SP12_CH_Text.txt
│   │   ├── SP12_CH_audio/
│   │   ├── SP13_CH_Text.txt
│   │   ├── SP13_CH_audio/
│   │   ├── SP14_CH_Text.txt
│   │   ├── SP14_CH_audio/
│   │   ├── SP16_CH_Text.txt
│   │   ├── SP16_CH_audio/
│   │   ├── SP17_CH_Text.txt
│   │   ├── SP17_CH_audio/
│   │   ├── SP18_CH_Text.txt
│   │   ├── SP18_CH_audio/
│   │   ├── SP21_CH_Text.txt
│   │   ├── SP21_CH_audio/
│   │   ├── SP22_CH_Text.txt
│   │   ├── SP22_CH_audio/
│   │   ├── SP23_CH_Text.txt
│   │   ├── SP23_CH_audio/
│   │   ├── SP24_CH_Text.txt
│   │   ├── SP24_CH_audio/
│   │   ├── SP25_CH_Text.txt
│   │   ├── SP25_CH_audio/
│   │   ├── SP26_CH_Text.txt
│   │   ├── SP26_CH_audio/
│   │   ├── SP27_CH_Text.txt
│   │   ├── SP27_CH_audio/
│   │   ├── SP28_CH_Text.txt
│   │   ├── SP28_CH_audio/
│   │   ├── SP29_CH_Text.txt
│   │   ├── SP29_CH_audio/
│   │   ├── SP30_CH_Text.txt
│   │   ├── SP30_CH_audio/
│   │   ├── SP31_CH_Text.txt
│   │   ├── SP31_CH_audio/
│   │   ├── SP32_CH_Text.txt
│   │   ├── SP32_CH_audio/
│   │   ├── SP33_CH_Text.txt
│   │   ├── SP33_CH_audio/
│   │   ├── SP34_CH_Text.txt
│   │   └── SP34_CH_audio/
│   │       └── [Audio files for Speaker 34]
│   │
│   ├── Southern_Dialect/
│   │   ├── SP1_S_Text.txt
│   │   ├── SP1_S_audio/
│   │   │   ├── SP1_S_M_1.wav
│   │   │   ├── SP1_S_M_2.wav
│   │   │   ├── ...
│   │   │   └── SP1_S_M_[n].wav
│   │   ├── SP2_S_Text.txt
│   │   ├── SP2_S_audio/
│   │   ├── SP3_S_Text.txt
│   │   ├── SP3_S_audio/
│   │   ├── SP4_S_Text.txt
│   │   ├── SP4_S_audio/
│   │   ├── SP5_S_Text.txt
│   │   ├── SP5_S_audio/
│   │   ├── SP6_S_Text.txt
│   │   ├── SP6_S_audio/
│   │   ├── SP7_S_Text.txt
│   │   ├── SP7_S_audio/
│   │   ├── SP8_S_Text.txt
│   │   ├── SP8_S_audio/
│   │   ├── SP9_S_Text.txt
│   │   ├── SP9_S_audio/
│   │   ├── SP10_S_Text.txt
│   │   ├── SP10_S_audio/
│   │   ├── SP12_S_Text.txt
│   │   ├── SP12_S_audio/
│   │   ├── SP13_S_Text.txt
│   │   ├── SP13_S_audio/
│   │   ├── SP15_S_Text.txt
│   │   ├── SP15_S_audio/
│   │   ├── SP16_S_Text.txt
│   │   ├── SP16_S_audio/
│   │   ├── SP17_S_Text.txt
│   │   ├── SP17_S_audio/
│   │   ├── SP18_S_Text.txt
│   │   ├── SP18_S_audio/
│   │   ├── SP19_S_Text.txt
│   │   ├── SP19_S_audio/
│   │   ├── SP20_S_Text.txt
│   │   ├── SP20_S_audio/
│   │   ├── SP21_S_Text.txt
│   │   ├── SP21_S_audio/
│   │   ├── SP22_S_Text.txt
│   │   ├── SP22_S_audio/
│   │   ├── SP24_S_Text.txt
│   │   ├── SP24_S_audio/
│   │   ├── SP25_S_Text.txt
│   │   ├── SP25_S_audio/
│   │   ├── SP27_S_Text.txt
│   │   ├── SP27_S_audio/
│   │   ├── SP28_S_Text.txt
│   │   ├── SP28_S_audio/
│   │   ├── SP29_S_Text.txt
│   │   ├── SP29_S_audio/
│   │   ├── SP30_S_Text.txt
│   │   ├── SP30_S_audio/
│   │   ├── SP32_S_Text.txt
│   │   ├── SP32_S_audio/
│   │   ├── SP33_S_Text.txt
│   │   ├── SP33_S_audio/
│   │   ├── SP34_S_Text.txt
│   │   ├── SP34_S_audio/
│   │   ├── SP35_S_Text.txt
│   │   ├── SP35_S_audio/
│   │   ├── SP36_S_Text.txt
│   │   └── SP36_S_audio/
│   │       └── [Audio files for Speaker 36]
│   │
│   └── Western_Dialect/
│       ├── SP1_KG_Text.txt
│       ├── SP1_KG_audio/
│       │   ├── SP1_KG_F_1.wav
│       │   ├── SP1_KG_F_2.wav
│       │   ├── ...
│       │   └── SP1_KG_F_[n].wav
│       ├── SP2_KG_Text.txt
│       ├── SP2_KG_audio/
│       ├── SP3_KG_Text.txt
│       ├── SP3_KG_audio/
│       ├── SP4_KG_Text.txt
│       ├── SP4_KG_audio/
│       ├── SP5_KG_Text.txt
│       ├── SP5_KG_audio/
│       ├── SP6_KG_Text.txt
│       ├── SP6_KG_audio/
│       ├── SP7_KG_Text.txt
│       ├── SP7_KG_audio/
│       ├── SP8_KG_Text.txt
│       ├── SP8_KG_audio/
│       ├── SP9_KG_Text.txt
│       ├── SP9_KG_audio/
│       ├── SP10_KG_Text.txt
│       ├── SP10_KG_audio/
│       ├── SP11_KG_Text.txt
│       ├── SP11_KG_audio/
│       ├── SP12_KG_Text.txt
│       ├── SP12_KG_audio/
│       ├── SP16_KG_Text.txt
│       ├── SP16_KG_audio/
│       ├── SP17_KG_Text.txt
│       ├── SP17_KG_audio/
│       ├── SP18_KG_Text.txt
│       ├── SP18_KG_audio/
│       ├── SP19_KG_Text.txt
│       ├── SP19_KG_audio/
│       ├── SP20_KG_Text.txt
│       ├── SP20_KG_audio/
│       ├── SP21_KG_Text.txt
│       ├── SP21_KG_audio/
│       ├── SP22_KG_Text.txt
│       ├── SP22_KG_audio/
│       ├── SP23_KG_Text.txt
│       ├── SP23_KG_audio/
│       ├── SP24_KG_Text.txt
│       ├── SP24_KG_audio/
│       ├── SP25_KG_Text.txt
│       ├── SP25_KG_audio/
│       ├── SP26_KG_Text.txt
│       ├── SP26_KG_audio/
│       ├── SP27_KG_Text.txt
│       ├── SP27_KG_audio/
│       ├── SP28_KG_Text.txt
│       ├── SP28_KG_audio/
│       ├── SP29_KG_Text.txt
│       ├── SP29_KG_audio/
│       ├── SP30_KG_Text.txt
│       ├── SP30_KG_audio/
│       ├── SP31_KG_Text.txt
│       ├── SP31_KG_audio/
│       ├── SP32_KG_Text.txt
│       └── SP32_KG_audio/
│           └── [Audio files for Speaker 32]
│
└── Test/
    ├── test_0001.wav
    ├── test_0002.wav
    ├── test_0003.wav
    ├── ...
    ├── test_0578.wav
    └── test_0579.wav
```

### Structure Notes
- **Each speaker has 2 items**: One text file with transcriptions and one audio folder with WAV files
- **Audio folders** contain individual utterances as separate WAV files
- **Speaker IDs** are not always consecutive (some numbers are skipped)
- **Text files** contain line-by-line transcriptions matching audio filenames
- **Test folder** contains unlabeled audio files for evaluation

## Dialect Categories

### 1. Central Dialect (THA - தஞ்சாவூர்/Thanjavur Region)
- **Number of Speakers**: 19 speakers
- **Text Files**: 19 transcription files
- **Audio Files**: 885 WAV files
- **Speaker IDs**: SP1-SP20 (excluding SP13)
- **Audio Format**: Individual speaker folders (e.g., `SP1_THA_audio/`)
- **Gender Identifier**: F (Female) in audio filenames
- **Sample Size per Speaker**: ~46-161 utterances per speaker

### 2. Northern Dialect (CH - சென்னை/Chennai Region)
- **Number of Speakers**: 30 speakers
- **Text Files**: 30 transcription files
- **Audio Files**: 1,696 WAV files
- **Speaker IDs**: SP1-SP34 (with some gaps)
- **Audio Format**: Individual speaker folders (e.g., `SP1_CH_audio/`)
- **Gender Identifier**: M (Male) in audio filenames
- **Sample Size per Speaker**: ~50-73 utterances per speaker

### 3. Southern Dialect (S - மதுரை/Madurai Region)
- **Number of Speakers**: 31 speakers
- **Text Files**: 31 transcription files
- **Audio Files**: 1,427 WAV files
- **Speaker IDs**: SP1-SP36 (with some gaps)
- **Audio Format**: Individual speaker folders (e.g., `SP1_S_audio/`)
- **Gender Identifier**: M (Male) in audio filenames
- **Sample Size per Speaker**: Variable utterances per speaker

### 4. Western Dialect (KG - கோயம்புத்தூர்/Coimbatore Region)
- **Number of Speakers**: 29 speakers
- **Text Files**: 29 transcription files
- **Audio Files**: 1,126 WAV files
- **Speaker IDs**: SP1-SP32 (with some gaps)
- **Audio Format**: Individual speaker folders (e.g., `SP1_KG_audio/`)
- **Gender Identifier**: F (Female) in audio filenames
- **Sample Size per Speaker**: Variable utterances per speaker

## Training Dataset Statistics

| Dialect | Region | Code | Speakers | Text Files | Audio Files | Gender |
|---------|--------|------|----------|------------|-------------|--------|
| Central | Thanjavur | THA | 19 | 19 | 885 | Female |
| Northern | Chennai | CH | 30 | 30 | 1,696 | Male |
| Southern | Madurai | S | 31 | 31 | 1,427 | Male |
| Western | Coimbatore | KG | 29 | 29 | 1,126 | Female |
| **Total** | - | - | **109** | **109** | **5,134** | Mixed |

## Test Dataset
- **Audio Files**: 579 WAV files
- **Format**: Sequential numbering (`test_0001.wav` to `test_0579.wav`)
- **Labels**: Not included (for evaluation purposes)
- **Purpose**: Model evaluation and benchmarking

## File Naming Conventions

### Transcription Text Files
- **Format**: `SP{SpeakerID}_{DialectCode}_Text.txt`
- **Examples**: 
  - `SP1_THA_Text.txt` (Central Dialect, Speaker 1)
  - `SP5_CH_Text.txt` (Northern Dialect, Speaker 5)
  - `SP10_S_Text.txt` (Southern Dialect, Speaker 10)
  - `SP15_KG_Text.txt` (Western Dialect, Speaker 15)

### Audio Files (Training)
- **Format**: `SP{SpeakerID}_{DialectCode}_{Gender}_{UtteranceNumber}.wav`
- **Examples**:
  - `SP1_THA_F_1.wav` (Speaker 1, Central, Female, Utterance 1)
  - `SP2_CH_M_50.wav` (Speaker 2, Northern, Male, Utterance 50)
  - `SP3_S_M_25.wav` (Speaker 3, Southern, Male, Utterance 25)
  - `SP4_KG_F_10.wav` (Speaker 4, Western, Female, Utterance 10)

### Audio Files (Testing)
- **Format**: `test_{NumberPadded}.wav`
- **Example**: `test_0001.wav`, `test_0099.wav`, `test_0579.wav`

## Data Format Details

### Audio Specifications
- **Format**: WAV (Waveform Audio File Format)
- **Encoding**: PCM (Pulse Code Modulation)
- **Extension**: `.wav`
- **Organization**: Organized in speaker-specific folders

### Transcription Format
- **Format**: Plain text files (`.txt`)
- **Encoding**: UTF-8 (Tamil Unicode)
- **Script**: Tamil script (தமிழ்)
- **Structure**: Line-by-line format
  - Each line contains: `{AudioFileName} {Transcription}`
  - Example: `SP1_THA_F_1 அப்பா ஊர்ல இல்லனா ஒனக்கு ஒரே கொண்டாட்டம் தான் போ.`

## Content Characteristics

### Speech Content
The dataset contains **spontaneous conversational Tamil speech** covering diverse topics:
- Daily life and family conversations
- Food and cooking
- Work and education
- Entertainment and leisure activities
- Social interactions
- Rural and urban life experiences
- Cultural practices

### Linguistic Features
- **Dialectal Variations**: Significant phonetic, lexical, and grammatical differences across dialects
- **Colloquial Language**: Natural, informal spoken Tamil
- **Code-Mixing**: Occasional English loanwords (e.g., "TV", "bike", "Facebook")
- **Regional Vocabulary**: Dialect-specific words and expressions
- **Sentence Length**: Variable (short to long utterances)

## Key Features

### 1. Multi-Dialect Coverage
- Four major Tamil dialects representing different geographical regions
- Captures linguistic diversity within the Tamil language

### 2. Speaker Diversity
- 109 unique speakers across all dialects
- Mix of male and female speakers
- Different age groups and backgrounds

### 3. Paired Audio-Text Data
- Each audio file has corresponding Tamil transcription
- Enables supervised learning for speech recognition
- Suitable for sequence-to-sequence modeling

### 4. Substantial Size
- Over 5,000 audio utterances for training
- 579 test samples for evaluation
- Sufficient data for deep learning models

### 5. Real-World Speech
- Spontaneous, natural conversations
- Varied speaking styles and speeds
- Realistic acoustic conditions

## Data Distribution

### Regional Balance
The dataset provides relatively balanced representation across dialects:
- Northern Dialect: 33% of audio files (largest)
- Southern Dialect: 28% of audio files
- Western Dialect: 22% of audio files
- Central Dialect: 17% of audio files (smallest)

### Speaker Distribution
- Average speakers per dialect: ~27 speakers
- Each speaker contributes multiple utterances
- Enables speaker-independent model training

## Recommended Use Cases

### 1. Dialect Classification
- Train classifiers to identify Tamil dialect from speech
- Multi-class classification (4 dialects)

### 2. Automatic Speech Recognition (ASR)
- Build dialect-specific ASR systems
- Train unified ASR models handling multiple dialects

### 3. Speaker Recognition
- Speaker identification within dialects
- Speaker verification tasks

### 4. Linguistic Analysis
- Study phonetic variations across Tamil dialects
- Analyze regional lexical differences
- Document spoken Tamil language

### 5. Transfer Learning
- Pre-train models on this dataset
- Fine-tune for related Tamil speech tasks

## Data Loading Considerations

### Training Data
```
For each dialect:
1. Read speaker text file (e.g., SP1_THA_Text.txt)
2. Parse line-by-line to get audio filename and transcription
3. Load corresponding audio file from speaker's audio folder
4. Create (audio, transcription, dialect_label) tuples
```

### Test Data
```
1. Load audio files from Test/ directory
2. Predict dialect or transcription
3. Evaluate against ground truth (if available)
```

## Data Quality Notes

### Strengths
- Clean transcriptions in Tamil Unicode
- Organized file structure
- Consistent naming conventions
- Paired audio-text alignment
- Natural spontaneous speech

### Considerations
- Some speaker IDs are non-sequential (gaps in numbering)
- Variable number of utterances per speaker
- No explicit metadata (age, gender, background) in separate files
- Test set labels not included in current structure
- Audio quality may vary across recordings

## Technical Specifications

### Required Tools
- **Audio Processing**: librosa, scipy, torchaudio, soundfile
- **Tamil Text Processing**: indic-nlp-library, Tamil Unicode support
- **Deep Learning**: PyTorch, TensorFlow, Keras
- **Data Management**: pandas, numpy

### Preprocessing Recommendations
1. **Audio Preprocessing**:
   - Normalize audio levels
   - Resample to consistent sample rate (16kHz recommended)
   - Extract features (MFCC, Mel-spectrogram, etc.)
   - Remove silence/trim audio

2. **Text Preprocessing**:
   - Tokenization for Tamil script
   - Handle mixed English-Tamil text
   - Normalize punctuation
   - Create vocabulary/character sets

3. **Data Augmentation**:
   - Time stretching
   - Pitch shifting
   - Adding background noise
   - SpecAugment for spectrograms

## Dataset Statistics Summary

| Metric | Value |
|--------|-------|
| Total Dialects | 4 |
| Total Speakers | 109 |
| Training Audio Files | 5,134 |
| Test Audio Files | 579 |
| Total Audio Files | 5,713 |
| Text Transcription Files | 109 |
| Audio Format | WAV |
| Text Encoding | UTF-8 (Tamil Unicode) |
| Gender Distribution | Mixed (Male & Female) |
| Speech Type | Spontaneous Conversational |

## Citation and Attribution
If using this dataset, please acknowledge the source and cite appropriately in your research publications.

## Version Information
- **Dataset Version**: 1.0
- **Last Updated**: January 2026
- **Language**: Tamil (தமிழ்)
- **Script**: Tamil Script

## Contact and Support
For questions, issues, or contributions related to this dataset, please contact the dataset maintainers.

---

**Note**: This dataset is intended for research and educational purposes in speech recognition, dialect identification, and natural language processing for the Tamil language.
