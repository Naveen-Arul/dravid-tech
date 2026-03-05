# 🚀 Submission Checklist for DravidianLangTech @ ACL 2026

## ✅ Mandatory Pre-Submission Checks

### Content Requirements
- [ ] Main content ≤ 4 pages (ACL workshop rule)
- [ ] References section properly formatted
- [ ] Abstract ≤ 200 words
- [ ] All figures have captions
- [ ] All tables have captions
- [ ] GitHub/code repository link included in paper
- [ ] Author names and affiliations correct

### Technical Validation
- [ ] LaTeX compiles without errors
  ```bash
  pdflatex main.tex
  bibtex main
  pdflatex main.tex
  pdflatex main.tex
  ```
- [ ] All citations resolve (no `[?]` in output)
- [ ] No overfull/underfull hbox warnings (or fixed)
- [ ] PDF < 10 MB file size

### Figures & Tables
- [ ] All figures readable in grayscale
- [ ] Figure resolution ≥ 300 DPI
- [ ] No pixelated or blurry images
- [ ] All axis labels visible and readable
- [ ] Color scheme accessible (colorblind-friendly)

### Writing Quality
- [ ] Abstract clearly states contribution
- [ ] No typos in title, author names, or abstract
- [ ] Conclusion summarizes key findings
- [ ] No broken sentences or grammar errors
- [ ] Numbers match between text and tables

### Ethical & Academic Standards
- [ ] No plagiarism (run through Turnitin/iThenticate if available)
- [ ] No self-plagiarism (reusing your own published text)
- [ ] Proper attribution for dataset/code
- [ ] Limitations section included
- [ ] Broader impact/ethics considered (optional but recommended)

### Reproducibility
- [ ] Code repository URL in paper
- [ ] README with setup instructions
- [ ] Requirements.txt or environment file
- [ ] Clear instructions to reproduce results
- [ ] Dataset access information

## 📋 DravidianLangTech Specific

- [ ] Team name format: `[Institution]_[YourName]`
- [ ] Task identifier: `Tamil Dialect Classification`
- [ ] Paper template: ACL 2026 format
- [ ] Submission system: OpenReview (TBD)
- [ ] Deadline: Check workshop website (typically March 2026)

## 🔍 Final Quality Checks

### Before Upload
- [ ] Read entire paper aloud (catches awkward phrasing)
- [ ] Verify all numbers are correct
- [ ] Check that Figure 1, 2, 3... match citations in text
- [ ] Confirm page count with `pdfinfo main.pdf`
- [ ] Test all URLs/links work

### Peer Review (Recommended)
- [ ] Get feedback from advisor
- [ ] Ask colleague to read abstract
- [ ] Have someone check math/results
- [ ] Verify claims are supported by experiments

## 🎯 Quick Pre-Flight Check (5 minutes)

Run these commands from `paper/` directory:

```bash
# 1. Compile LaTeX
pdflatex main.tex && bibtex main && pdflatex main.tex && pdflatex main.tex

# 2. Check page count
pdfinfo main.pdf | grep Pages

# 3. Verify file size
ls -lh main.pdf

# 4. Check for undefined references
grep "??" main.pdf || echo "All citations resolved"
```

## 📤 Submission Steps

1. **Export final PDF**: `main.pdf`
2. **Prepare supplementary materials** (if any): code.zip
3. **Log into submission system**: OpenReview link from workshop website
4. **Fill metadata**:
   - Title (exact match with paper)
   - Authors & affiliations
   - Abstract (copy-paste from paper)
   - Keywords: Tamil, dialect classification, low-resource NLP
5. **Upload files**:
   - Main paper PDF
   - Optional: supplementary material
6. **Submit**
7. **Download confirmation email/PDF**

## 🔄 After Submission

- [ ] Save confirmation email
- [ ] Add paper to CV/publication list
- [ ] Prepare rebuttal strategy (reviews come ~1 month later)
- [ ] Continue GitHub maintenance (issues, PRs)

---

## ✨ Status

**Current Status**: References added ✅ | Language polished ✅ | Ready for compilation

**Next Action**: Compile LaTeX → Review PDF → Get advisor feedback → Submit

**Estimated Time to Submission Ready**: 1-2 hours

---

*Last Updated: January 2026*
