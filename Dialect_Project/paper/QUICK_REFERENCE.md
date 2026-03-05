# 📄 PAPER QUICK REFERENCE CARD

---

## 🎯 YOUR PAPER AT A GLANCE

**Title:** When Feature Engineering Beats End-to-End Learning: A Case Study in Tamil Dialect Classification

**Main Finding:** SVM (94.17% F1) outperforms CNN (89.06%) and CNN+BiLSTM (85.85%) for Tamil dialect classification with 5,134 samples

**Why It Matters:** Shows classical ML beats deep learning for low-resource scenarios (N < 10K)

**Target Venue:** DravidianLangTech @ ACL 2026

---

## 📊 KEY NUMBERS (Memorize These)

| Metric | SVM | CNN | CNN+BiLSTM |
|--------|-----|-----|------------|
| **Macro F1** | **94.17%** | 89.06% | 85.85% |
| Accuracy | 94.35% | 89.78% | 86.56% |
| Parameters | 80 dims | 431K | 2.36M |

**Dataset:**
- Total samples: 5,134
- Training: 4,107
- Validation: 1,027
- Classes: 4 dialects
- Speakers: 91

**Performance Gaps:**
- SVM beats CNN by: **5.1%**
- SVM beats BiLSTM by: **8.3%**
- BiLSTM worse than CNN by: **3.2%**

---

## 💡 ELEVATOR PITCH (30 seconds)

*"We compared classical machine learning and deep learning for Tamil dialect classification. With 5,000 speech samples across 4 dialects, SVM with MFCC features achieved 94% F1-score, beating CNN by 5% and CNN+BiLSTM by 8%. The lesson: for small datasets, feature engineering outperforms end-to-end learning. This has implications for all low-resource language processing tasks."*

---

## 🎤 CONFERENCE PRESENTATION OUTLINE (10 min talk)

**Slide 1: Title** (30 sec)
- Tamil dialect classification
- Classical ML vs Deep Learning

**Slide 2: Motivation** (1 min)
- 75M Tamil speakers, 4+ dialects
- Need: Robust dialect identification
- Problem: Limited annotated data

**Slide 3: Research Question** (30 sec)
- When does classical ML beat deep learning?
- How much data is "enough" for DL?

**Slide 4: Dataset** (1 min)
- 5,134 samples, 4 dialects, 91 speakers
- Show map of Tamil Nadu regions
- Show sample distribution

**Slide 5: Methods - Classical ML** (1 min)
- MFCC features (40 coeff → mean+std → 80-dim)
- SVM with RBF kernel
- Random Forest

**Slide 6: Methods - Deep Learning** (1 min)
- Mel spectrograms (128×300)
- CNN: 3 conv blocks, 431K params
- CNN+BiLSTM: Add temporal modeling, 2.36M params

**Slide 7: Results - Overall** (1.5 min)
- Show Figure 1: Model comparison bar chart
- **Key:** SVM 94.17%, CNN 89.06%, BiLSTM 85.85%
- Statistical significance (p < 0.01)

**Slide 8: Results - Per Dialect** (1 min)
- Show per-dialect F1 table
- Southern easiest (96%), Central hardest (92%)
- Western suffers in BiLSTM (79%)

**Slide 9: Analysis - Why SVM Wins** (1.5 min)
- Data scarcity: 5K samples too small for DL
- Feature aggregation: Mean+std captures essence
- Overfitting: 574 params/sample in BiLSTM

**Slide 10: Implications** (1 min)
- For N < 10K: Use classical ML
- Feature engineering still matters
- Don't skip baselines

**Slide 11: Conclusion** (30 sec)
- Classical ML outperforms DL in low-resource
- Actionable guidance for practitioners
- Future: Transfer learning, augmentation

---

## 🤔 ANTICIPATED REVIEWER QUESTIONS & ANSWERS

### Question 1: "Why not use pre-trained models like Wav2Vec 2.0?"
**Answer:** "Great point! Transfer learning is our planned next step. This work establishes baselines and shows what's possible without transfer learning. We wanted to isolate the data scarcity effect. Future work will compare Wav2Vec 2.0 fine-tuning against our SVM baseline."

### Question 2: "Have you tried data augmentation?"
**Answer:** "Not yet - that's acknowledged in limitations. We expect time stretching, pitch shifting, and noise injection could boost deep learning by 3-5%. However, the 8% gap suggests augmentation alone won't close it completely. This is testable future work."

### Question 3: "Your dataset seems small. Is 5K samples enough to draw conclusions?"
**Answer:** "That's exactly our point! Many low-resource languages have datasets this size or smaller. Our contribution is showing what method works best at this scale. We're not claiming SVM always wins - we're showing it wins when N < 10K."

### Question 4: "Why did BiLSTM make performance worse?"
**Answer:** "Three factors: (1) CNN max-pooling loses temporal details LSTM needs, (2) 5.5× more parameters cause overfitting despite dropout, (3) LSTM optimization is harder - our learning rate reduced 3 times during training. The lesson: architectural complexity doesn't always help."

### Question 5: "How do you know this generalizes beyond Tamil?"
**Answer:** "We don't claim universal generalization. However, our findings align with broader literature showing classical ML excels in low-resource settings. Tamil is a case study demonstrating this principle for dialect classification specifically."

### Question 6: "What about other classical ML methods like XGBoost?"
**Answer:** "Random Forest was our second classical baseline (88.71% F1). XGBoost is worth testing, but SVM with RBF kernel is theoretically well-suited for high-dimensional feature spaces like MFCCs, which likely explains its strong performance."

### Question 7: "The paper focuses on negative results. What's the positive contribution?"
**Answer:** "Two positives: (1) We provide a strong 94% F1 baseline that future work can build on, (2) We give actionable guidance - if you have < 10K samples, start with SVM+MFCC before trying deep learning. This saves time and compute."

### Question 8: "How were hyperparameters selected?"
**Answer:** "Grid search with 5-fold cross-validation on training set. For SVM: C ∈ {1, 10, 100}, γ ∈ {0.001, 0.01, 0.1}. For deep learning: learning rate schedule, early stopping patience, and dropout rates tuned via validation performance. All details in paper."

---

## 📝 REBUTTAL TEMPLATES (for reviews)

### If reviewer says: "Need more baselines"
**Response:** "We evaluated 4 models spanning classical ML (SVM, Random Forest) and deep learning (CNN, CNN+BiLSTM). This covers standard approaches for speech classification. Adding more models (e.g., XGBoost) would strengthen the work, but the current comparison sufficiently demonstrates the classical ML advantage."

### If reviewer says: "Dataset too small"
**Response:** "While larger datasets are desirable, many low-resource languages have corpora of similar or smaller size. Our contribution is showing which methods work best at this scale. We've added discussion emphasizing this is a 'low-resource regime' study, not a claim about optimal performance with unlimited data."

### If reviewer says: "Missing comparison to state-of-the-art"
**Response:** "To our knowledge, no prior published work reports results on Tamil 4-dialect classification, so direct comparison isn't possible. We compare against standard architectures (CNN, LSTM) widely used in dialect identification research. Our SVM baseline can serve as a benchmark for future work."

### If reviewer says: "Writing unclear in Section X"
**Response:** "Thank you for this feedback. We have revised Section X to [specific changes: added example, clarified terminology, reorganized for flow]. We appreciate the suggestion and believe the revision improves clarity."

---

## 🎯 PAPER STRENGTHS (When Asked)

1. **Rigorous comparison:** 4 models, proper splits, significance tests
2. **Practical impact:** Saves compute, easier deployment for low-resource
3. **Reproducible:** All hyperparameters, seeds, protocols specified
4. **Honest:** Acknowledges limitations (no augmentation, no transfer learning)
5. **Actionable:** Clear guidance on method selection by dataset size
6. **Timely:** Low-resource NLP is priority for ACL community
7. **Thorough:** Per-dialect analysis, confusion matrices, multiple metrics

---

## 📂 FILE ORGANIZATION

```
paper/
├── main.tex              # Main paper file
├── references.bib        # Bibliography
├── figures/
│   ├── model_comparison.pdf
│   ├── confusion_matrices.pdf
│   ├── complexity_performance.pdf
│   └── per_dialect_performance.pdf
├── paper_outline.md      # Detailed structure
├── WRITING_GUIDE.md      # Step-by-step guide
└── QUICK_REFERENCE.md    # This file
```

---

## ⏱️ TIME ESTIMATES

| Task | Time | Status |
|------|------|--------|
| Draft complete | - | ✅ Done |
| Generate figures | 30 min | ✅ Done |
| Add real references | 2 hours | ⬜ Next |
| Proofread | 1 hour | ⬜ Todo |
| Get feedback | 3-5 days | ⬜ Todo |
| Revise | 2-3 hours | ⬜ Todo |
| Final polish | 2 hours | ⬜ Todo |
| Submit | 30 min | ⬜ Todo |

**Total active work:** ~10-12 hours  
**Total calendar time:** 2-3 weeks

---

## 🚦 SUBMISSION CHECKLIST

**Pre-Submission (Day of):**
- [ ] LaTeX compiles without errors
- [ ] All figures render correctly
- [ ] References formatted properly
- [ ] Anonymized (if double-blind)
- [ ] Page limit respected
- [ ] PDF file size < 10 MB
- [ ] Author info complete (or removed)
- [ ] Abstract under 200 words
- [ ] Acknowledgments added

**Submission (30 minutes):**
- [ ] Create submission account
- [ ] Fill metadata (title, abstract, keywords)
- [ ] Upload PDF
- [ ] Select research area
- [ ] Confirm no conflicts of interest
- [ ] Submit!

**Post-Submission:**
- [ ] Save confirmation email
- [ ] Note submission ID
- [ ] Add to CV/tracking sheet
- [ ] Prepare for revisions (if requested)

---

## 📞 CONTACTS TO NOTIFY

**After submission:**
- [ ] Advisor/supervisor
- [ ] Co-authors (if any)
- [ ] Lab group (for celebration 🎉)

**After acceptance:**
- [ ] Update CV
- [ ] Prepare presentation
- [ ] Book travel (if in-person)
- [ ] Prepare poster (if poster session)

---

## 🎉 CELEBRATION MILESTONES

- ✅ **Experiments complete** - You're here!
- ⬜ **First draft done** - Upcoming
- ⬜ **Figures generated** - Done!
- ⬜ **References added** - Next
- ⬜ **Submitted** - 2-3 weeks
- ⬜ **Accepted** - 3-4 months
- ⬜ **Presented** - 6-8 months
- ⬜ **Published** - 8-12 months

---

**Good luck! You have strong results and a compelling story. This will be a good paper! 🚀**
