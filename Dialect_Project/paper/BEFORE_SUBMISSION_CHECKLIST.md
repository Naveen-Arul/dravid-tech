# Pre-Submission Checklist for DravidianLangTech 2026

## 🚨 CRITICAL UPDATES REQUIRED

### 1. Author Information (main_acm.tex, Lines 39-68)
**Current Status**: ❌ PLACEHOLDER

Replace these sections:
```latex
\author{Author Name 1}
\affiliation{%
  \institution{Your Institution}
  \city{City}
  \state{State}
  \country{Country}
}
\email{author1@institution.edu}
```

**Action Required**:
- [ ] Replace "Author Name 1/2/3" with REAL names
- [ ] Names must MATCH Google Form submission EXACTLY
- [ ] Remove ALL salutations (Dr., Prof., Mr., Ms., etc.)
- [ ] Update institution names
- [ ] Update cities, states, countries
- [ ] Update email addresses
- [ ] Update `\shortauthors` command (Line 69)

### 2. GitHub Repository Link
**Current Status**: ❌ PLACEHOLDER

Replace in THREE locations:
```
https://github.com/your-username/dravid-tech-builders
```

**Locations in main_acm.tex**:
- [ ] Line ~85: Abstract section
- [ ] Line ~118: Introduction section  
- [ ] Line ~348: Before acknowledgments

**What to Upload to GitHub**:
- All training/inference scripts
- Model architectures
- Feature extraction code  
- Preprocessing scripts
- Requirements.txt / environment.yml
- README with instructions
- Trained model checkpoints (optional, can use external hosting)

### 3. Dataset Citation
**Current Status**: ⚠️ PENDING ORGANIZERS

When organizers provide official BibTeX:
- [ ] Add to references.bib
- [ ] Cite in Dataset section (Section 3)
- [ ] Replace placeholder reference

### 4. Results - Update with Final Numbers
**Current Status**: ⚠️ VERIFY

Verify these results match your final submission files:

**Dialect Classification (Subtask 1)**:
- [ ] SVM F1-score: 94.17%
- [ ] CNN F1-score: 89.06%
- [ ] CNN+BiLSTM F1-score: 85.85%
- [ ] Per-dialect scores in Table 3

**Tamil ASR (Subtask 2)**:
- [ ] Wav2Vec2-Base WER: 18.5%
- [ ] Wav2Vec2-XLSR-53 WER: 15.3%
- [ ] Match official test set evaluation

### 5. Conference Information (Lines 26-28)
**Current Status**: ⚠️ APPROXIMATE

Update when official details announced:
```latex
\acmConference[DravidianLangTech 2026]{...}{August 2026}{Bangkok, Thailand}
```

---

## 📋 SUBMISSION REQUIREMENTS CHECKLIST

### Format Compliance
- [x] Uses ACM sigconf template
- [x] Title format: `Dravid-Tech-Builders@DravidianLangTech 2026: ...`
- [ ] Author names match Google Form
- [ ] No salutations in author names
- [x] Maximum 4 pages (before references)
- [ ] GitHub link included and working

### Content Quality
- [ ] Grammar checked (Grammarly/LanguageTool)
- [ ] Spell-checked (all technical terms)
- [ ] Plagiarism checked (Turnitin/Copyscape)
- [ ] No self-plagiarism
- [ ] Results are reproducible
- [ ] All figures/tables have captions
- [ ] All citations formatted correctly

### Technical Accuracy
- [ ] All numbers match submission files
- [ ] Method descriptions are complete
- [ ] Hyperparameters documented
- [ ] Random seeds mentioned (for reproducibility)
- [ ] Hardware/software environment described

### References
- [x] BibTeX format (ACM-Reference-Format)
- [ ] Dataset citation included
- [x] All papers cited properly
- [ ] No broken citations
- [ ] URLs working (if included)

---

## ⚠️ DESK REJECTION TRIGGERS

Your paper WILL BE REJECTED without review if:
- ❌ Missing author names
- ❌ Missing GitHub code link (for team submissions)
- ❌ Exceeds 4 pages (excluding references)
- ❌ Does not use ACM template
- ❌ Incorrect title format

---

## 🔍 FINAL REVIEW STEPS

### Before Compilation
1. [ ] All updates above completed
2. [ ] Figures placed in figures/ directory
3. [ ] References.bib has all entries

### After Compilation
4. [ ] PDF opens without errors
5. [ ] All figures visible and clear
6. [ ] All tables formatted correctly
7. [ ] Page count ≤ 4 (before references)
8. [ ] No compilation warnings (or resolved)

### Pre-Submission
9. [ ] Run grammar checker
10. [ ] Run plagiarism checker
11. [ ] Test GitHub link in browser
12. [ ] Verify all URLs in paper work
13. [ ] Check author order is correct
14. [ ] Confirm email addresses are correct

### Submission
15. [ ] PDF renamed: `DravidTechBuilders_DravidianLangTech2026.pdf`
16. [ ] Uploaded to OpenReview portal
17. [ ] Submission confirmation received
18. [ ] Backup copy saved

---

## 📝 QUICK EDIT GUIDE

### To Update Authors (Example)
```latex
\author{Rajesh Kumar}
\affiliation{%
  \institution{Anna University}
  \city{Chennai}
  \state{Tamil Nadu}
  \country{India}
}
\email{rajesh.k@annauniv.edu}
```

### To Update GitHub (Example)
```latex
Code available at: \texttt{https://github.com/rajesh-kumar/dravid-tamil-asr}
```

### To Add a Figure (Example)
```latex
\begin{figure}[h]
  \centering
  \includegraphics[width=\columnwidth]{figures/confusion_matrix.pdf}
  \caption{Confusion matrix for SVM classifier showing dialect classification errors.}
  \Description{A 4x4 confusion matrix showing prediction accuracy across four Tamil dialects.}
  \label{fig:confusion}
\end{figure}
```

---

## 📧 CONTACT INFORMATION

If you have questions during submission:
- 📧 bharathib@ssn.edu.in
- 📧 bharathiraja.akr@gmail.com  
- 📧 dravidianlangtech@gmail.com

**Submission Portal**:  
https://openreview.net/group?id=aclweb.org/ACL/2026/Workshop/DravidianLangTech

---

## 🎯 TIMELINE REMINDER

| Task | Status |
|------|--------|
| Complete experiments | ✅ Done |
| Generate submission files | ✅ Done |
| Write paper | ✅ Done |
| Update placeholders | ❌ TODO |
| Grammar/plagiarism check | ❌ TODO |
| GitHub repository ready | ❌ TODO |
| Submit to OpenReview | ❌ TODO |

---

**Priority Level**: 🔴 HIGH - Update placeholders immediately before submission deadline!

**Estimated Time to Complete Updates**: 30-60 minutes

**Last Reviewed**: February 27, 2026
