# DravidianLangTech 2026 Paper Submission

## Paper Details
- **File**: `main_acm.tex`
- **Format**: ACM Conference Proceedings (sigconf)
- **Title Format**: Dravid-Tech-Builders@DravidianLangTech 2026: [Title]
- **Page Limit**: 4 pages (excluding references and appendix)

## Submission Checklist

### MANDATORY Requirements ✓
- [x] Title follows format: `TEAM_NAME@DravidianLangTech 2026: Title`
- [ ] Author names match Google Form submission
- [ ] No salutations (Dr., Prof., etc.) in author names
- [x] Uses ACM LaTeX template (sigconf)
- [ ] GitHub link included (UPDATE WITH YOUR ACTUAL GITHUB URL)
- [x] Maximum 4 pages before references
- [x] Dataset citations included
- [ ] Grammar check completed
- [ ] Plagiarism check completed (including self-plagiarism)
- [ ] Reproducibility information provided

### Before Submission
1. **Update Author Information** (Lines 39-68 in main_acm.tex):
   - Replace placeholder names with actual author names
   - Ensure names EXACTLY match those in Google Form
   - Remove any titles (Dr., Prof., etc.)
   - Update affiliations, cities, and email addresses

2. **Update GitHub Link** (Multiple locations):
   - Line 39 in abstract
   - Line 89 under "Code Availability"
   - Line 348 before acknowledgments
   - Replace `https://github.com/your-username/dravid-tech-builders` with actual URL

3. **Dataset Citation**:
   - Add official DravidianLangTech 2026 dataset BibTeX entry when provided
   - Citation placeholder is in references.bib

4. **Grammar and Spell Check**:
   - Run through Grammarly or similar tool
   - Check technical terms and Tamil transliterations

5. **Plagiarism Check**:
   - Use Turnitin or similar service
   - Ensure no self-plagiarism from previous work

## Compilation Instructions

### Using Overleaf (Recommended)
1. Create new project on Overleaf
2. Upload `main_acm.tex` and `references.bib`
3. Set compiler to: **PDFLaTeX**
4. Compile the document

### Using Local LaTeX Installation
```bash
# Navigate to paper directory
cd Dialect_Project/paper/

# Compile (run multiple times for references)
pdflatex main_acm.tex
bibtex main_acm
pdflatex main_acm.tex
pdflatex main_acm.tex

# Or use latexmk for automatic compilation
latexmk -pdf main_acm.tex
```

### Required LaTeX Packages
The ACM template requires:
- `acmart` document class
- `graphicx` (for figures)
- `booktabs` (for tables)
- Standard packages included in most LaTeX distributions

## Paper Structure

### Current Sections
1. **Introduction** - Overview of both subtasks
2. **Related Work** - Dialect identification, Tamil speech, classical vs deep learning
3. **Dataset** - Statistics and preprocessing
4. **Methodology**
   - Subtask 1: Dialect Classification (SVM, RF, CNN, BiLSTM)
   - Subtask 2: Tamil ASR (Wav2Vec2)
5. **Results**
   - Subtask 1: Classification results
   - Subtask 2: ASR results
6. **Discussion** - Why classical ML outperforms, when temporal modeling hurts
7. **Conclusion** - Summary and future work

### Page Count Check
- Main content: ~3.8 pages
- References: ~0.5 pages
- Total: ~4.3 pages
- **Action**: Slightly condense Discussion or move some analysis to appendix if needed

## Key Findings to Highlight

### Subtask 1 (Dialect Classification)
- **SVM**: 94.17% F1-score (BEST)
- **CNN**: 89.06% F1-score
- **CNN+BiLSTM**: 85.85% F1-score
- Classical ML outperforms deep learning by 5-8%
- Key insight: Feature engineering > end-to-end learning for N < 10K samples

### Subtask 2 (Tamil ASR)
- **Wav2Vec2-Base**: 18.5% WER
- **Wav2Vec2-XLSR-53**: 15.3% WER (BEST)
- Transfer learning from multilingual models is effective

## Figures and Tables

Current tables included:
- Table 1: Dataset statistics by dialect
- Table 2: Model comparison results
- Table 3: Per-dialect F1-scores

To add figures:
1. Place images in `figures/` directory
2. Use this format:
```latex
\begin{figure}[h]
  \centering
  \includegraphics[width=\columnwidth]{figures/your_figure.pdf}
  \caption{Your caption here.}
  \Description{Accessibility description for screen readers.}
  \label{fig:yourlabel}
\end{figure}
```

## Submission Process

1. **Paper Submission Portal**: https://openreview.net/group?id=aclweb.org/ACL/2026/Workshop/DravidianLangTech

2. **Final Checks Before Upload**:
   - [ ] PDF compiles without errors
   - [ ] All figures/tables are visible
   - [ ] References are formatted correctly
   - [ ] GitHub link works
   - [ ] Page count ≤ 4 pages (before references)
   - [ ] File name: `DravidTechBuilders_DravidianLangTech2026.pdf`

3. **Contact for Queries**:
   - bharathib@ssn.edu.in
   - bharathiraja.akr@gmail.com
   - dravidianlangtech@gmail.com

## Important Notes

⚠️ **DESK REJECTION Criteria** (Avoid these!):
- Missing author names
- Missing GitHub code link
- Exceeds 4 pages (before references)
- Does not use ACM template
- Incorrect title format

✅ **Quality Checklist**:
- Sufficient information for reproducibility
- No grammatical errors
- No plagiarism (check with tool)
- Proper citations with BibTeX
- Follow ACL content policies

## LaTeX Template Source
- Template: ACM Conference Proceedings Primary Article Template
- URL: https://www.overleaf.com/latex/templates/acm-conference-proceedings-primary-article-template/wbvnghjbzwpc
- Document class: `\documentclass[sigconf]{acmart}`

## License and Copyright
Ensure you complete the ACM copyright form when requested and copy the generated LaTeX commands into the preamble.

---

**Last Updated**: February 27, 2026  
**Team**: Dravid-Tech-Builders  
**Shared Task**: DravidianLangTech 2026 - Tamil Dialect Classification and ASR
