# Dravid-Tech-Builders@DravidianLangTech 2026

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![ACL 2026](https://img.shields.io/badge/ACL-2026-green.svg)](https://2026.aclweb.org/)

> **A Comparative Study of Classical and Deep Learning Approaches for Tamil Dialect Classification and Speech Recognition**

This repository contains the implementation and research paper for our participation in the **DravidianLangTech 2026 Shared Task** on Tamil dialect classification and automatic speech recognition (ASR).

---

## 📄 Paper

**Title:** Dravid-Tech-Builders@DravidianLangTech 2026: A Comparative Study of Classical and Deep Learning Approaches for Tamil Dialect Classification and Speech Recognition

**Conference:** ACL 2026 Workshop on Speech, Vision and Language Technologies for Dravidian Languages

**Submission Venue:** [DravidianLangTech 2026 Workshop](https://sites.google.com/view/dravidianlangtech-2026/)

**Key Findings:**
- 🏆 SVM with MFCC features achieves **94.17% macro F1-score** for dialect classification
- 📊 Traditional machine learning outperforms deep learning in low-resource scenarios (5,134 samples)
- 🎯 Wav2Vec2-XLSR-53 achieves **15.3% WER** for Tamil ASR using transfer learning
- 💡 Analysis reveals that feature engineering with classical ML excels when training data is limited

---

## 👥 Authors

<table>
<tr>
  <td align="center">
    <a href="https://openreview.net/profile?id=~Kalaivani_K_S1">
      <img src="https://via.placeholder.com/100" width="100px;" alt="Kalaivani K S"/>
      <br />
      <sub><b>Kalaivani K S</b></sub>
    </a>
    <br />
    <sub>Faculty Mentor</sub>
    <br />
    <sub>📧 kalaivani.cse@kongu.edu</sub>
  </td>
  <td align="center">
    <a href="https://openreview.net/profile?id=~NAVEEN_A2">
      <img src="https://via.placeholder.com/100" width="100px;" alt="Naveen A"/>
      <br />
      <sub><b>Naveen A</b></sub>
    </a>
    <br />
    <sub>Lead Researcher</sub>
    <br />
    <sub>📧 naveena.23aid@kongu.edu</sub>
  </td>
  <td align="center">
    <a href="https://openreview.net/profile?id=~KARTHIYAYINI_P2">
      <img src="https://via.placeholder.com/100" width="100px;" alt="Karthiyayini P"/>
      <br />
      <sub><b>Karthiyayini P</b></sub>
    </a>
    <br />
    <sub>Researcher</sub>
    <br />
    <sub>📧 karthiyayinip.23aid@kongu.edu</sub>
  </td>
</tr>
</table>

**Affiliation:** Department of Artificial Intelligence & Data Science  
Kongu Engineering College, Perundurai, Erode, Tamil Nadu, India

---

## 🎯 Project Overview

### Subtask 1: Tamil Dialect Classification

Classify Tamil speech recordings into **4 regional dialects**:

| Dialect | Region | Samples | Speakers |
|---------|--------|---------|----------|
| **Central** | Thanjavur (THA) | 885 | 20 |
| **Northern** | Chennai (CH) | 1,696 | 27 |
| **Southern** | Madurai (S) | 1,427 | 24 |
| **Western** | Coimbatore (KG) | 1,126 | 20 |
| **Total** | | **5,134** | **91** |

**Models Implemented:**
- ✅ Support Vector Machine (SVM) - **Best: 94.17% F1**
- ✅ Random Forest - 88.71% F1
- ✅ Convolutional Neural Network (CNN) - 89.06% F1
- ✅ CNN + Bidirectional LSTM - 85.85% F1

**Features:**
- MFCC (Mel-Frequency Cepstral Coefficients) - 40 coefficients
- Mel Spectrograms - 128 bands

### Subtask 2: Tamil Automatic Speech Recognition (ASR)

Transform spoken Tamil into written transcriptions using **transfer learning**.

**Models:**
- 🎤 Wav2Vec2-Base - 18.5% WER
- 🏆 Wav2Vec2-XLSR-53 - **15.3% WER** (multilingual pre-trained)

**Approach:** Fine-tune pre-trained Wav2Vec2 models on Tamil dialect speech data with CTC loss.

---

## 📂 Repository Structure

```
dravid-tech/
├── Dialect_Project/
│   ├── subtask-1-dialect-classification/
│   │   ├── scripts/                    # All Python training scripts
│   │   │   ├── 01_generate_metadata.py
│   │   │   ├── 02_sanity_check.py
│   │   │   ├── 03_preprocess_audio.py
│   │   │   ├── 04_extract_features.py
│   │   │   ├── 05_train_classifier.py  # SVM, Random Forest
│   │   │   ├── 02_train_cnn.py
│   │   │   ├── 03_train_cnn_bilstm.py
│   │   │   └── run_pipeline.py         # Complete pipeline
│   │   └── docs/                       # Documentation
│   │
│   ├── subtask-2-tamil-asr/
│   │   ├── scripts/
│   │   │   ├── 01_prepare_dataset.py
│   │   │   ├── 02_finetune_wav2vec2.py
│   │   │   ├── 03_generate_predictions.py
│   │   │   └── run_pipeline.py
│   │   ├── requirements.txt
│   │   └── README.md
│   │
│   ├── paper/                          # Research paper (LaTeX)
│   │   ├── main.tex
│   │   ├── main_acl.tex               # ACL 2026 submission
│   │   ├── references.bib
│   │   └── figures/
│   │
│   ├── create_remaining_files.py
│   ├── generate_submission.py
│   └── README.md
│
└── README.md                           # This file
```

**Note:** Large files (datasets, trained models, results) are excluded from the repository per `.gitignore`. See documentation for download instructions.

---

## 🚀 Quick Start

### Prerequisites

```bash
# Python 3.8 or higher
python --version

# Install dependencies
pip install numpy pandas scikit-learn tensorflow torch torchaudio
pip install transformers datasets jiwer librosa soundfile
```

### Running Dialect Classification

```bash
cd Dialect_Project/subtask-1-dialect-classification/scripts

# Complete pipeline (preprocessing → feature extraction → training → evaluation)
python run_pipeline.py

# Or run step by step:
python 01_generate_metadata.py
python 02_sanity_check.py
python 03_preprocess_audio.py
python 04_extract_features.py
python 05_train_classifier.py
```

### Running Tamil ASR

```bash
cd Dialect_Project/subtask-2-tamil-asr

# Install ASR-specific requirements
pip install -r requirements.txt

# Complete pipeline
python scripts/run_pipeline.py

# Or run individual steps:
python scripts/00_preflight_check.py
python scripts/01_prepare_dataset.py
python scripts/02_finetune_wav2vec2.py
python scripts/03_generate_predictions.py
python scripts/04_evaluate_model.py
```

---

## 📊 Results Summary

### Dialect Classification Performance

| Model | F1-Score | Precision | Recall | Accuracy |
|-------|----------|-----------|--------|----------|
| **SVM** | **0.9417** | 0.9414 | 0.9422 | 94.35% |
| Random Forest | 0.8871 | 0.9039 | 0.8761 | 88.90% |
| CNN | 0.8906 | 0.8989 | 0.8870 | 89.78% |
| CNN+BiLSTM | 0.8585 | 0.8640 | 0.8544 | 86.56% |

### Per-Dialect Performance (SVM)

| Dialect | F1-Score | Notes |
|---------|----------|-------|
| Southern (Madurai) | **0.960** | Most distinguishable |
| Western (Coimbatore) | 0.948 | Clear phonological markers |
| Northern (Chennai) | 0.939 | Standard dialect |
| Central (Thanjavur) | 0.919 | Most challenging |

### ASR Performance

| Model | WER | CER | Parameters |
|-------|-----|-----|------------|
| Wav2Vec2-Base | 18.5% | 7.2% | 95M |
| **Wav2Vec2-XLSR-53** | **15.3%** | **5.8%** | 300M |

---

## 🔬 Key Contributions

1. **Empirical Analysis:** Demonstrated that traditional ML with feature engineering outperforms deep learning when training data is limited (< 10K samples)

2. **Low-Resource Strategy:** Validated SVM + MFCC as an effective baseline for Dravidian language dialect classification

3. **Transfer Learning:** Successfully applied multilingual pre-trained models (Wav2Vec2-XLSR-53) for Tamil ASR

4. **Comparative Study:** Systematic comparison of 6 different approaches (4 classification + 2 ASR models) on the same dataset

---

## 📖 Documentation

- **[Subtask 1 Documentation](Dialect_Project/subtask-1-dialect-classification/docs/README.md)** - Detailed guide for dialect classification
- **[Subtask 2 Documentation](Dialect_Project/subtask-2-tamil-asr/README.md)** - ASR implementation guide
- **[Paper Draft](Dialect_Project/paper/main_acl.tex)** - LaTeX source for ACL 2026 submission
- **[Project Overview](Dialect_Project/README.md)** - Complete project documentation

---

## 🎓 Citation

If you use this code or reference our work, please cite:

```bibtex
@inproceedings{kalaivani2026dravidtech,
  title={Dravid-Tech-Builders@DravidianLangTech 2026: A Comparative Study of Classical and Deep Learning Approaches for Tamil Dialect Classification and Speech Recognition},
  author={Kalaivani K S and Naveen A and Karthiyayini P},
  booktitle={Proceedings of the Sixth Workshop on Speech, Vision, and Language Technologies for Dravidian Languages},
  year={2026},
  month={July},
  publisher={Association for Computational Linguistics}
}
```

---

## 📦 Dataset

This work uses the **DravidianLangTech 2026 Shared Task Dataset** for Tamil dialect classification and ASR.

**Dataset Statistics:**
- **Training:** 9.22 hours of Tamil speech (5,134 samples)
- **Testing:** 2.05 hours (579 samples)
- **Sampling Rate:** 16 kHz
- **Dialects:** 4 regional varieties
- **Format:** WAV audio + text transcriptions

**Access:** The dataset is provided by the shared task organizers. Please refer to the [shared task website](https://sites.google.com/view/dravidianlangtech-2026/) for access instructions.

---

## 🛠️ Tech Stack

**Languages & Frameworks:**
- Python 3.8+
- TensorFlow / Keras (Deep Learning)
- PyTorch + Torchaudio (Wav2Vec2)
- Scikit-learn (Classical ML)

**Key Libraries:**
- `transformers` - Hugging Face Transformers (Wav2Vec2)
- `datasets` - Dataset management
- `librosa` - Audio processing
- `soundfile` - Audio I/O
- `jiwer` - WER/CER metrics
- `pandas`, `numpy` - Data manipulation
- `matplotlib`, `seaborn` - Visualization

---

## 📄 License

This project is licensed under the **Creative Commons Attribution 4.0 International License (CC BY 4.0)**.

You are free to:
- **Share** — copy and redistribute the material
- **Adapt** — remix, transform, and build upon the material

Under the following terms:
- **Attribution** — You must give appropriate credit, provide a link to the license, and indicate if changes were made.

See [LICENSE](https://creativecommons.org/licenses/by/4.0/) for details.

---

## 🤝 Contributing

We welcome contributions! If you'd like to:
- Report bugs or issues
- Suggest improvements
- Add new features

Please open an issue or submit a pull request on GitHub.

---

## 📧 Contact

For questions, collaborations, or discussions:

- **Kalaivani K S** - [kalaivani.cse@kongu.edu](mailto:kalaivani.cse@kongu.edu) | [OpenReview Profile](https://openreview.net/profile?id=~Kalaivani_K_S1)
- **Naveen A** - [naveena.23aid@kongu.edu](mailto:naveena.23aid@kongu.edu) | [OpenReview Profile](https://openreview.net/profile?id=~NAVEEN_A2)
- **Karthiyayini P** - [karthiyayinip.23aid@kongu.edu](mailto:karthiyayinip.23aid@kongu.edu) | [OpenReview Profile](https://openreview.net/profile?id=~KARTHIYAYINI_P2)

**Institution:** Department of AI & Data Science, Kongu Engineering College, Perundurai, Erode - 638060, Tamil Nadu, India

---

## 🙏 Acknowledgments

- **DravidianLangTech 2026 Organizers** for providing the shared task dataset and evaluation framework
- **Kongu Engineering College** for computational resources and institutional support
- **ACL 2026 Workshop** for the opportunity to present our research

---

## 📈 Project Status

- ✅ Dialect Classification - **Complete** (94.17% F1)
- ✅ Tamil ASR - **Complete** (15.3% WER)
- ✅ Research Paper - **Ready for Submission**
- 🚀 Code Repository - **Public & Documented**

**Last Updated:** March 5, 2026

---

<div align="center">

**[🔗 GitHub Repository](https://github.com/Naveen-Arul/dravid-tech)** | **[📄 Paper (ACL 2026)](Dialect_Project/paper/main_acl.tex)** | **[🎯 Workshop Website](https://sites.google.com/view/dravidianlangtech-2026/)**

Made with ❤️ by Dravid-Tech-Builders

</div>
