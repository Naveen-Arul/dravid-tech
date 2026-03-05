import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns
from matplotlib import rcParams

# Configure publication-quality settings
rcParams['font.family'] = 'serif'
rcParams['font.serif'] = ['Times New Roman']
rcParams['font.size'] = 10
rcParams['axes.labelsize'] = 11
rcParams['axes.titlesize'] = 12
rcParams['xtick.labelsize'] = 10
rcParams['ytick.labelsize'] = 10
rcParams['legend.fontsize'] = 9
rcParams['figure.dpi'] = 300
rcParams['savefig.dpi'] = 300
rcParams['savefig.bbox'] = 'tight'

# Use grayscale-friendly colors
colors = {
    'svm': '#2c3e50',      # Dark blue-gray
    'rf': '#7f8c8d',       # Medium gray
    'cnn': '#34495e',      # Blue-gray
    'bilstm': '#95a5a6'    # Light gray
}

# ============================================================
# FIGURE 1: Model Performance Comparison
# ============================================================
def create_figure1_comparison(figures_dir):
    """Bar chart comparing all models (F1-scores)"""
    fig, ax = plt.subplots(figsize=(5, 3))
    
    models = ['SVM', 'Random\nForest', 'CNN', 'CNN+\nBiLSTM']
    f1_scores = [0.9417, 0.8871, 0.8906, 0.8585]
    colors_list = [colors['svm'], colors['rf'], colors['cnn'], colors['bilstm']]
    
    bars = ax.bar(models, f1_scores, color=colors_list, 
                  edgecolor='black', linewidth=1.2, alpha=0.8)
    
    # Add value labels on bars
    for bar, score in zip(bars, f1_scores):
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height + 0.005,
                f'{score:.4f}',
                ha='center', va='bottom', fontsize=9, fontweight='bold')
    
    # Highlight best model
    bars[0].set_edgecolor('black')
    bars[0].set_linewidth(2.5)
    
    ax.set_ylabel('Macro F1-Score', fontweight='bold')
    ax.set_ylim(0.82, 0.97)
    ax.set_title('Model Performance Comparison', fontweight='bold', pad=10)
    ax.grid(axis='y', alpha=0.3, linestyle='--')
    ax.axhline(y=0.9417, color='black', linestyle=':', linewidth=1, alpha=0.5)
    
    plt.tight_layout()
    plt.savefig(os.path.join(figures_dir, 'model_comparison.pdf'), format='pdf')
    plt.savefig(os.path.join(figures_dir, 'model_comparison.png'), format='png')
    print("✓ Figure 1 saved: model_comparison.pdf/.png")
    plt.close()

# ============================================================
# FIGURE 2: Confusion Matrices (3-panel)
# ============================================================
def create_figure2_confusion_matrices(figures_dir):
    """Three confusion matrices side-by-side"""
    fig, axes = plt.subplots(1, 3, figsize=(7, 2.2))
    
    # Confusion matrices data (from your results)
    cm_svm = np.array([
        [165, 9, 1, 2],
        [11, 318, 6, 4],
        [3, 5, 276, 2],
        [3, 6, 6, 210]
    ])
    
    cm_cnn = np.array([
        [139, 5, 26, 7],
        [2, 310, 6, 21],
        [6, 3, 268, 9],
        [2, 7, 11, 205]
    ])
    
    cm_bilstm = np.array([
        [145, 15, 4, 13],
        [8, 311, 3, 17],
        [7, 10, 257, 12],
        [8, 31, 10, 176]
    ])
    
    labels = ['Central', 'Northern', 'Southern', 'Western']
    short_labels = ['C', 'N', 'S', 'W']
    cms = [cm_svm, cm_cnn, cm_bilstm]
    titles = ['(a) SVM', '(b) CNN', '(c) CNN+BiLSTM']
    
    for ax, cm, title in zip(axes, cms, titles):
        # Normalize by row for better visualization
        cm_norm = cm.astype('float') / cm.sum(axis=1)[:, np.newaxis]
        
        im = ax.imshow(cm_norm, interpolation='nearest', cmap='Greys', 
                      vmin=0, vmax=1)
        ax.set_title(title, fontsize=10, fontweight='bold')
        
        # Add text annotations
        for i in range(4):
            for j in range(4):
                color = 'white' if cm_norm[i, j] > 0.5 else 'black'
                text = ax.text(j, i, f'{cm[i, j]}',
                             ha="center", va="center", color=color, fontsize=8)
        
        ax.set_xticks(np.arange(4))
        ax.set_yticks(np.arange(4))
        ax.set_xticklabels(short_labels, fontsize=9)
        ax.set_yticklabels(short_labels, fontsize=9)
        
        if ax == axes[0]:
            ax.set_ylabel('True Label', fontsize=9, fontweight='bold')
        
        ax.set_xlabel('Predicted', fontsize=9, fontweight='bold')
    
    plt.tight_layout()
    plt.savefig(os.path.join(figures_dir, 'confusion_matrices.pdf'), format='pdf')
    plt.savefig(os.path.join(figures_dir, 'confusion_matrices.png'), format='png')
    print("✓ Figure 2 saved: confusion_matrices.pdf/.png")
    plt.close()

# ============================================================
# FIGURE 3: Model Complexity vs Performance
# ============================================================
def create_figure3_complexity(figures_dir):
    """Scatter plot: Parameters vs F1-score"""
    fig, ax = plt.subplots(figsize=(4.5, 3))
    
    # Data: (parameters in thousands, F1-score, model name)
    data = [
        (0.08, 0.9417, 'SVM', colors['svm'], 250),
        (0.1, 0.8871, 'RF', colors['rf'], 200),
        (431, 0.8906, 'CNN', colors['cnn'], 300),
        (2356, 0.8585, 'CNN+BiLSTM', colors['bilstm'], 350)
    ]
    
    for params, f1, name, color, size in data:
        ax.scatter(params, f1, s=size, c=color, alpha=0.8, 
                  edgecolors='black', linewidth=1.5, label=name, zorder=3)
    
    # Annotations
    ax.annotate('SVM\n(Best)', xy=(0.08, 0.9417), xytext=(2, 0.93),
                arrowprops=dict(arrowstyle='->', lw=1.5, color='black'),
                fontsize=9, fontweight='bold', ha='left')
    
    ax.annotate('CNN+BiLSTM\n(5.5× params,\n3.2% worse)', 
                xy=(2356, 0.8585), xytext=(1000, 0.87),
                arrowprops=dict(arrowstyle='->', lw=1.5, color='gray'),
                fontsize=8, ha='center')
    
    ax.set_xlabel('Parameters (thousands)', fontweight='bold')
    ax.set_ylabel('Macro F1-Score', fontweight='bold')
    ax.set_title('Model Complexity vs Performance', fontweight='bold', pad=10)
    ax.set_xscale('log')
    ax.set_xlim(0.05, 5000)
    ax.set_ylim(0.84, 0.96)
    ax.grid(True, alpha=0.3, linestyle='--', which='both')
    ax.legend(loc='lower left', fontsize=8, frameon=True, fancybox=False, 
             edgecolor='black')
    
    plt.tight_layout()
    plt.savefig(os.path.join(figures_dir, 'complexity_performance.pdf'), format='pdf')
    plt.savefig(os.path.join(figures_dir, 'complexity_performance.png'), format='png')
    print("✓ Figure 3 saved: complexity_performance.pdf/.png")
    plt.close()

# ============================================================
# SUPPLEMENTARY FIGURE: Per-Dialect Comparison
# ============================================================
def create_supplementary_per_dialect(figures_dir):
    """Grouped bar chart: F1 by dialect and model"""
    fig, ax = plt.subplots(figsize=(6, 3))
    
    dialects = ['Central', 'Northern', 'Southern', 'Western']
    svm_f1 = [0.9192, 0.9394, 0.9600, 0.9481]
    cnn_f1 = [0.8528, 0.9337, 0.8978, 0.8779]
    bilstm_f1 = [0.8406, 0.8810, 0.9179, 0.7946]
    
    x = np.arange(len(dialects))
    width = 0.25
    
    bars1 = ax.bar(x - width, svm_f1, width, label='SVM', 
                   color=colors['svm'], alpha=0.8, edgecolor='black', linewidth=1)
    bars2 = ax.bar(x, cnn_f1, width, label='CNN', 
                   color=colors['cnn'], alpha=0.8, edgecolor='black', linewidth=1)
    bars3 = ax.bar(x + width, bilstm_f1, width, label='CNN+BiLSTM', 
                   color=colors['bilstm'], alpha=0.8, edgecolor='black', linewidth=1)
    
    ax.set_xlabel('Dialect', fontweight='bold')
    ax.set_ylabel('F1-Score', fontweight='bold')
    ax.set_title('Per-Dialect Performance', fontweight='bold', pad=10)
    ax.set_xticks(x)
    ax.set_xticklabels(dialects)
    ax.set_ylim(0.75, 1.0)
    ax.legend(loc='lower right', fontsize=9, frameon=True, 
             fancybox=False, edgecolor='black')
    ax.grid(axis='y', alpha=0.3, linestyle='--')
    
    plt.tight_layout()
    plt.savefig(os.path.join(figures_dir, 'per_dialect_performance.pdf'), format='pdf')
    plt.savefig(os.path.join(figures_dir, 'per_dialect_performance.png'), format='png')
    print("✓ Supplementary figure saved: per_dialect_performance.pdf/.png")
    plt.close()

# ============================================================
# Main execution
# ============================================================
if __name__ == '__main__':
    import os
    # Use absolute path
    figures_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'paper', 'figures')
    os.makedirs(figures_dir, exist_ok=True)
    
    print("\n" + "="*60)
    print("GENERATING PUBLICATION-QUALITY FIGURES")
    print("="*60 + "\n")
    
    print("Creating Figure 1: Model Comparison...")
    create_figure1_comparison(figures_dir)
    
    print("Creating Figure 2: Confusion Matrices...")
    create_figure2_confusion_matrices(figures_dir)
    
    print("Creating Figure 3: Complexity vs Performance...")
    create_figure3_complexity(figures_dir)
    
    print("Creating Supplementary Figure: Per-Dialect Performance...")
    create_supplementary_per_dialect(figures_dir)
    
    print("\n" + "="*60)
    print("✅ ALL FIGURES GENERATED SUCCESSFULLY!")
    print("="*60)
    print("\nOutput directory: paper/figures/")
    print("Formats: PDF (for LaTeX) + PNG (for preview)")
    print("\nYou can now compile the LaTeX paper with these figures.")
