# PAPER OUTLINE
## Classical vs Deep Learning for Tamil Dialect Classification

**Target Venue:** DravidianLangTech @ ACL 2026  
**Paper Type:** Short paper (4 pages + references)  
**Target Date:** March 2026 submission

---

## PAPER STRUCTURE

### Title Options
1. "Classical Machine Learning Outperforms Deep Learning for Low-Resource Tamil Dialect Classification"
2. "When Feature Engineering Beats End-to-End Learning: A Case Study in Tamil Dialect Classification"
3. "Revisiting Baselines: SVM Outperforms CNN+BiLSTM for Tamil Dialect Identification"

**Recommended:** Option 2 (balanced, interesting, not confrontational)

---

### Abstract (150-200 words)
- **Problem:** Tamil dialect classification across 4 regional variants
- **Gap:** Deep learning assumed superior, but baselines often skipped
- **Method:** Compare SVM (MFCC features) vs CNN vs CNN+BiLSTM (5,134 samples)
- **Results:** SVM achieves 94.17% F1, CNN 89.06%, CNN+BiLSTM 85.85%
- **Insight:** Classical ML with engineered features superior for low-resource scenarios
- **Impact:** Challenges universal deep learning superiority, validates feature engineering

---

### 1. Introduction (0.75 pages)

**Hook:** 
- Tamil: 75M+ speakers, 4+ major dialects
- Dialect variation impacts ASR, NLP tools
- Need robust dialect identification

**Problem:**
- Limited annotated dialect corpora
- Most work focuses on high-resource languages
- Deep learning dominates recent literature

**Gap:**
- Strong baselines (SVM, RF) often overlooked
- Unclear when DL outperforms classical ML
- Data requirements for DL not well studied for dialects

**Contribution:**
1. First systematic comparison: classical ML vs DL for Tamil dialects
2. Dataset: 5,134 samples across Central/Northern/Southern/Western
3. Strong baseline: SVM achieves 94.17% F1-score
4. Empirical evidence: Classical ML > DL for N < 10K
5. Actionable insights: When to use feature engineering vs end-to-end

---

### 2. Related Work (0.5 pages)

**2.1 Dialect Identification**
- Arabic dialects (Biadsy et al., Ali et al.)
- Mandarin dialects (Li et al.)
- German dialects
- **Gap:** Limited Tamil dialect work

**2.2 Tamil Speech Processing**
- ASR systems (IIT-M, etc.)
- TTS systems
- **Gap:** Dialect-specific models rare

**2.3 Classical ML vs Deep Learning for Speech**
- i-vectors + SVM (early work)
- End-to-end DNNs (recent trend)
- **Gap:** Systematic comparison missing for low-resource settings

---

### 3. Dataset (0.5 pages)

**3.1 Dialect Coverage**
- Central (Thanjavur): 885 samples, 20 speakers
- Northern (Chennai): 1,696 samples
- Southern (Madurai): 1,427 samples
- Western (Coimbatore): 1,126 samples
- **Total:** 5,134 audio files

**3.2 Data Characteristics**
- Spontaneous speech, read speech
- 16 kHz sampling rate
- Tamil script transcriptions
- Speaker demographics

**3.3 Preprocessing**
- Mono conversion
- Silence removal
- Normalization to [-1, 1]

**Table 1: Dataset Statistics**

---

### 4. Methods (1 page)

**4.1 Feature Extraction**

**Approach 1: MFCC (for SVM/RF)**
- 40 MFCC coefficients per frame
- 25ms window, 10ms hop
- Mean + standard deviation → 80-dim vector
- Captures spectral envelope

**Approach 2: Mel Spectrograms (for CNN/BiLSTM)**
- 128 mel bins
- Fixed 300 frames (padding/truncation)
- Input: (128, 300, 1)
- Preserves temporal structure

**4.2 Classical ML Models**

**SVM:**
- RBF kernel, C=10, γ=0.001
- StandardScaler normalization
- Grid search for hyperparameters

**Random Forest:**
- 200 trees, max depth=30
- Class weight balancing

**4.3 Deep Learning Models**

**CNN:**
- 3 Conv2D blocks (32→64→128 filters)
- BatchNorm + MaxPool + Dropout (0.3)
- Dense(128) → Softmax(4)
- 431,172 parameters

**CNN + BiLSTM:**
- Same CNN front-end
- Reshape to sequence (37, 2048)
- BiLSTM(128) for temporal modeling
- 2,356,228 parameters

**4.4 Training Setup**
- 80/20 train/val split (stratified)
- Adam optimizer, batch size 16
- Early stopping (patience=10)
- ReduceLROnPlateau (patience=5)

**4.5 Evaluation Metrics**
- Macro F1-score (primary)
- Precision, Recall, Accuracy
- Per-dialect performance
- Confusion matrices

---

### 5. Results (1 page)

**5.1 Overall Performance**

**Table 2: Model Comparison**
| Model       | Macro F1 | Accuracy | Parameters |
|-------------|----------|----------|------------|
| SVM         | **0.9417** | 94.35% | 80 dims   |
| Random Forest | 0.8871 | 88.90% | N/A       |
| CNN         | 0.8906   | 89.78% | 431K      |
| CNN+BiLSTM  | 0.8585   | 86.56% | 2.36M     |

**Key Finding:** SVM outperforms all models by 5.1-8.3%

**5.2 Per-Dialect Analysis**

**Table 3: F1-Scores by Dialect**
| Dialect  | SVM   | CNN   | BiLSTM |
|----------|-------|-------|--------|
| Central  | 0.919 | 0.853 | 0.841  |
| Northern | 0.939 | 0.934 | 0.881  |
| Southern | 0.960 | 0.898 | 0.918  |
| Western  | 0.948 | 0.878 | 0.795  |

**Observations:**
- Southern easiest (0.960), Central hardest (0.919)
- Western suffers most in BiLSTM (0.795)
- SVM consistent across all dialects

**5.3 Confusion Analysis**

**Figure 1: Confusion Matrices** (3-panel)
- Most confusion: Central ↔ Northern (geographic proximity)
- Southern most distinct (phonological differences)

---

### 6. Discussion (0.75 pages)

**6.1 Why Classical ML Outperforms DL?**

**Data Scarcity:**
- 5,134 samples insufficient for DL
- DL typically needs 10K+ per class
- SVM generalizes better with limited data

**Feature Engineering Effectiveness:**
- MFCC captures phonetic distinctions
- Mean+std aggregation robust to speaker variation
- Temporal patterns too noisy for small data

**Overfitting:**
- CNN+BiLSTM: 574 params/sample
- SVM: Implicit regularization via margin
- More parameters ≠ better performance

**6.2 When BiLSTM Hurts Performance**

**Surprising Result:** Adding temporal modeling decreased F1 by 3.2%

**Reasons:**
1. Information bottleneck: CNN compression loses details
2. Sequence length mismatch: Fixed 37 steps arbitrary
3. Optimization difficulty: LSTM harder to train
4. Insufficient data for temporal patterns

**6.3 Practical Implications**

**For Researchers:**
- Don't skip strong baselines
- Feature engineering still valuable
- Dataset size dictates method choice

**For Low-Resource Languages:**
- Start with classical ML + MFCCs
- Consider DL only with:
  - 10K+ samples per class, OR
  - Transfer learning (Wav2Vec 2.0), OR
  - Strong data augmentation

---

### 7. Conclusion (0.25 pages)

**Summary:**
- Compared SVM vs CNN vs CNN+BiLSTM for Tamil dialect ID
- SVM with MFCC features: 94.17% F1 (best)
- Deep learning underperforms by 5-8% on 5K samples
- Feature engineering remains competitive for low-resource

**Limitations:**
- Single dataset, 4 dialects only
- No data augmentation tested
- No transfer learning (future work)

**Future Work:**
- Expand to more Tamil dialects (10+ variants)
- Test transfer learning (Wav2Vec 2.0)
- Apply to dialect-aware ASR
- Cross-lingual dialect transfer (Dravidian family)

**Takeaway:**
> "For low-resource dialect classification, classical ML with domain-informed features outperforms end-to-end deep learning. Researchers should establish strong baselines before pursuing architectural sophistication."

---

### 8. References (0.5 pages)

**Categories:**
1. Dialect identification (Arabic, Mandarin, German)
2. Tamil speech processing
3. MFCC features for speech
4. Classical ML for speech (i-vectors, SVM)
5. Deep learning for speech (CNN, RNN/LSTM)
6. Low-resource language processing
7. Feature engineering vs end-to-end learning

---

## FIGURES & TABLES

**Table 1:** Dataset statistics by dialect  
**Table 2:** Overall model comparison  
**Table 3:** Per-dialect F1-scores  
**Figure 1:** Confusion matrices (3-panel: SVM, CNN, BiLSTM)  
**Figure 2:** F1-score comparison bar chart  
**Figure 3:** Model complexity vs performance scatter plot  

---

## WRITING TIMELINE

**Week 1 (Jan 22-28):**
- Day 1-2: Draft Methods + Results
- Day 3-4: Draft Introduction + Related Work
- Day 5-6: Draft Discussion + Conclusion
- Day 7: First complete draft

**Week 2 (Jan 29 - Feb 4):**
- Day 1-2: Refine figures and tables
- Day 3-4: Polish writing, check flow
- Day 5-6: Get feedback from advisor/colleagues
- Day 7: Incorporate feedback

**Week 3 (Feb 5-11):**
- Day 1-2: Final polishing
- Day 3-4: Format for ACL template
- Day 5: Proofread, check references
- Day 6-7: Submit!

---

## TARGET VENUE DETAILS

**DravidianLangTech @ ACL 2026**
- Workshop on Dravidian languages
- Focus: Tamil, Telugu, Malayalam, Kannada
- Accepts: short (4 pages) and long (8 pages) papers
- Review: Double-blind
- Format: ACL LaTeX template
- Deadline: Typically March (check CFP)

**Why good fit:**
- Tamil language focus
- Low-resource emphasis
- Practical applications valued
- Comparative studies welcome

---

## KEY MESSAGES TO EMPHASIZE

1. **Strong negative result:** Deep learning doesn't always win
2. **Actionable insight:** Data size matters (< 10K → classical ML)
3. **Rigorous comparison:** 4 models, proper evaluation
4. **Practical impact:** Saves computation, deployment easier
5. **Community contribution:** Strong baseline for future work

---

*Paper outline ready for drafting!*  
*Next step: Write full paper in LaTeX*
