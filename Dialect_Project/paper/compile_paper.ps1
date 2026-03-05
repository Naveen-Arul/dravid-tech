# PowerShell Script to Compile ACM Paper
# Run this script from the paper directory

Write-Host "================================================" -ForegroundColor Cyan
Write-Host "   DravidianLangTech 2026 Paper Compilation" -ForegroundColor Cyan
Write-Host "================================================" -ForegroundColor Cyan
Write-Host ""

# Check if LaTeX is installed
$latexCheck = Get-Command pdflatex -ErrorAction SilentlyContinue
if (-not $latexCheck) {
    Write-Host "ERROR: pdflatex not found!" -ForegroundColor Red
    Write-Host "Please install a LaTeX distribution (e.g., MiKTeX or TeX Live)" -ForegroundColor Yellow
    Write-Host "Or use Overleaf: https://www.overleaf.com" -ForegroundColor Yellow
    exit 1
}

Write-Host "✓ LaTeX installation found" -ForegroundColor Green
Write-Host ""

# Set the main file
$mainFile = "main_acm"

# Check if main file exists
if (-not (Test-Path "$mainFile.tex")) {
    Write-Host "ERROR: $mainFile.tex not found!" -ForegroundColor Red
    Write-Host "Please ensure you're in the correct directory." -ForegroundColor Yellow
    exit 1
}

Write-Host "Compiling $mainFile.tex..." -ForegroundColor Cyan
Write-Host ""

# First pass
Write-Host "[1/4] Running pdflatex (first pass)..." -ForegroundColor Yellow
pdflatex -interaction=nonstopmode "$mainFile.tex" | Out-Null
if ($LASTEXITCODE -ne 0) {
    Write-Host "ERROR: First pdflatex pass failed!" -ForegroundColor Red
    Write-Host "Check $mainFile.log for details" -ForegroundColor Yellow
    exit 1
}

# BibTeX pass
Write-Host "[2/4] Running bibtex..." -ForegroundColor Yellow
bibtex "$mainFile" | Out-Null
if ($LASTEXITCODE -ne 0) {
    Write-Host "WARNING: BibTeX encountered issues" -ForegroundColor Yellow
    Write-Host "References may not be complete" -ForegroundColor Yellow
}

# Second pass
Write-Host "[3/4] Running pdflatex (second pass)..." -ForegroundColor Yellow
pdflatex -interaction=nonstopmode "$mainFile.tex" | Out-Null

# Third pass (final)
Write-Host "[4/4] Running pdflatex (final pass)..." -ForegroundColor Yellow
pdflatex -interaction=nonstopmode "$mainFile.tex" | Out-Null

if ($LASTEXITCODE -eq 0) {
    Write-Host ""
    Write-Host "================================================" -ForegroundColor Green
    Write-Host "   ✓ COMPILATION SUCCESSFUL!" -ForegroundColor Green
    Write-Host "================================================" -ForegroundColor Green
    Write-Host ""
    Write-Host "Output: $mainFile.pdf" -ForegroundColor Cyan
    
    # Check page count
    Write-Host ""
    Write-Host "Checking page count..." -ForegroundColor Cyan
    
    # Try to extract page count from log file
    if (Test-Path "$mainFile.log") {
        $logContent = Get-Content "$mainFile.log" -Raw
        if ($logContent -match "Output written.*?\((\d+) page") {
            $pageCount = $Matches[1]
            Write-Host "Total pages: $pageCount" -ForegroundColor Cyan
            
            if ([int]$pageCount -gt 4) {
                Write-Host ""
                Write-Host "⚠ WARNING: Paper exceeds 4 pages (before references)!" -ForegroundColor Red
                Write-Host "Please review and condense content to meet the limit." -ForegroundColor Yellow
            } else {
                Write-Host "✓ Page count within limits" -ForegroundColor Green
            }
        }
    }
    
    Write-Host ""
    Write-Host "Next steps:" -ForegroundColor Cyan
    Write-Host "1. Review the PDF output" -ForegroundColor White
    Write-Host "2. Update author information (see ACM_PAPER_README.md)" -ForegroundColor White
    Write-Host "3. Add your GitHub repository link" -ForegroundColor White
    Write-Host "4. Run grammar and plagiarism checks" -ForegroundColor White
    Write-Host "5. Submit to OpenReview portal" -ForegroundColor White
    Write-Host ""
    
    # Open PDF if available
    $openPDF = Read-Host "Open PDF now? (y/n)"
    if ($openPDF -eq 'y' -or $openPDF -eq 'Y') {
        Start-Process "$mainFile.pdf"
    }
    
} else {
    Write-Host ""
    Write-Host "================================================" -ForegroundColor Red
    Write-Host "   ✗ COMPILATION FAILED!" -ForegroundColor Red
    Write-Host "================================================" -ForegroundColor Red
    Write-Host ""
    Write-Host "Check $mainFile.log for error details" -ForegroundColor Yellow
    exit 1
}

# Clean up auxiliary files (optional)
Write-Host ""
$cleanup = Read-Host "Clean up auxiliary files (.aux, .log, .bbl, etc.)? (y/n)"
if ($cleanup -eq 'y' -or $cleanup -eq 'Y') {
    Write-Host "Cleaning up..." -ForegroundColor Cyan
    Remove-Item "$mainFile.aux", "$mainFile.log", "$mainFile.bbl", "$mainFile.blg", "$mainFile.out", "$mainFile.toc" -ErrorAction SilentlyContinue
    Write-Host "✓ Cleanup complete" -ForegroundColor Green
}

Write-Host ""
Write-Host "Done!" -ForegroundColor Cyan
