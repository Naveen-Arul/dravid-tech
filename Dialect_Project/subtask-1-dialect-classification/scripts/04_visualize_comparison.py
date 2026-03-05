import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns

# Set style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (14, 10)
plt.rcParams['font.size'] = 11

# Create figure with subplots
fig = plt.figure(figsize=(16, 12))
gs = fig.add_gridspec(3, 3, hspace=0.3, wspace=0.3)

# ============================================================
# 1. MODEL COMPARISON - F1 SCORES
# ============================================================
ax1 = fig.add_subplot(gs[0, :])
models = ['SVM\n(Phase 1)', 'CNN\n(Phase 2A)', 'CNN + BiLSTM\n(Phase 2B)']
f1_scores = [0.9417, 0.8906, 0.8585]
colors = ['#2ecc71', '#3498db', '#e74c3c']

bars = ax1.bar(models, f1_scores, color=colors, alpha=0.7, edgecolor='black', linewidth=2)
ax1.set_ylabel('Macro F1-Score', fontsize=14, fontweight='bold')
ax1.set_title('Model Performance Comparison - Tamil Dialect Classification', 
              fontsize=16, fontweight='bold', pad=20)
ax1.set_ylim(0.8, 1.0)
ax1.axhline(y=0.9417, color='green', linestyle='--', linewidth=2, alpha=0.5, label='SVM Baseline')
ax1.grid(axis='y', alpha=0.3)

# Add value labels on bars
for i, (bar, score) in enumerate(zip(bars, f1_scores)):
    height = bar.get_height()
    ax1.text(bar.get_x() + bar.get_width()/2., height + 0.01,
             f'{score:.4f}\n({score*100:.2f}%)',
             ha='center', va='bottom', fontsize=13, fontweight='bold')

ax1.legend(fontsize=11)

# ============================================================
# 2. PER-DIALECT F1 COMPARISON
# ============================================================
ax2 = fig.add_subplot(gs[1, :])

dialects = ['Central', 'Northern', 'Southern', 'Western']
svm_f1 = [0.9192, 0.9394, 0.9600, 0.9481]
cnn_f1 = [0.8528, 0.9337, 0.8978, 0.8779]
bilstm_f1 = [0.8406, 0.8810, 0.9179, 0.7946]

x = np.arange(len(dialects))
width = 0.25

bars1 = ax2.bar(x - width, svm_f1, width, label='SVM', color='#2ecc71', alpha=0.8, edgecolor='black')
bars2 = ax2.bar(x, cnn_f1, width, label='CNN', color='#3498db', alpha=0.8, edgecolor='black')
bars3 = ax2.bar(x + width, bilstm_f1, width, label='CNN+BiLSTM', color='#e74c3c', alpha=0.8, edgecolor='black')

ax2.set_xlabel('Dialect', fontsize=13, fontweight='bold')
ax2.set_ylabel('F1-Score', fontsize=13, fontweight='bold')
ax2.set_title('Per-Dialect Performance Comparison', fontsize=14, fontweight='bold', pad=15)
ax2.set_xticks(x)
ax2.set_xticklabels(dialects, fontsize=12)
ax2.set_ylim(0.75, 1.0)
ax2.legend(fontsize=11, loc='lower right')
ax2.grid(axis='y', alpha=0.3)

# ============================================================
# 3. MODEL COMPLEXITY vs PERFORMANCE
# ============================================================
ax3 = fig.add_subplot(gs[2, 0])

model_names = ['SVM', 'CNN', 'CNN+BiLSTM']
params = [0.08, 431, 2356]  # in thousands (SVM=80 features)
f1_perf = [0.9417, 0.8906, 0.8585]

colors_scatter = ['#2ecc71', '#3498db', '#e74c3c']
sizes = [200, 300, 400]

for i, (name, param, f1, color, size) in enumerate(zip(model_names, params, f1_perf, colors_scatter, sizes)):
    ax3.scatter(param, f1, s=size, c=color, alpha=0.7, edgecolors='black', linewidth=2, label=name)
    ax3.annotate(name, (param, f1), xytext=(10, 10), textcoords='offset points', 
                fontsize=10, fontweight='bold')

ax3.set_xlabel('Parameters (thousands)', fontsize=12, fontweight='bold')
ax3.set_ylabel('Macro F1-Score', fontsize=12, fontweight='bold')
ax3.set_title('Complexity vs Performance', fontsize=13, fontweight='bold')
ax3.set_xscale('log')
ax3.set_ylim(0.84, 0.95)
ax3.grid(True, alpha=0.3)
ax3.legend(fontsize=9)

# ============================================================
# 4. ACCURACY COMPARISON
# ============================================================
ax4 = fig.add_subplot(gs[2, 1])

accuracies = [94.35, 89.78, 86.56]
ax4.barh(models, accuracies, color=colors, alpha=0.7, edgecolor='black', linewidth=2)
ax4.set_xlabel('Accuracy (%)', fontsize=12, fontweight='bold')
ax4.set_title('Overall Accuracy', fontsize=13, fontweight='bold')
ax4.set_xlim(80, 100)
ax4.grid(axis='x', alpha=0.3)

for i, (model, acc) in enumerate(zip(models, accuracies)):
    ax4.text(acc + 0.5, i, f'{acc:.2f}%', va='center', fontsize=11, fontweight='bold')

# ============================================================
# 5. MACRO METRICS COMPARISON
# ============================================================
ax5 = fig.add_subplot(gs[2, 2])

metrics = ['Precision', 'Recall', 'F1-Score']
svm_metrics = [0.9414, 0.9422, 0.9417]
cnn_metrics = [0.8989, 0.8870, 0.8906]
bilstm_metrics = [0.8640, 0.8544, 0.8585]

x_metrics = np.arange(len(metrics))
width_metrics = 0.25

ax5.bar(x_metrics - width_metrics, svm_metrics, width_metrics, label='SVM', 
        color='#2ecc71', alpha=0.8, edgecolor='black')
ax5.bar(x_metrics, cnn_metrics, width_metrics, label='CNN', 
        color='#3498db', alpha=0.8, edgecolor='black')
ax5.bar(x_metrics + width_metrics, bilstm_metrics, width_metrics, label='CNN+BiLSTM', 
        color='#e74c3c', alpha=0.8, edgecolor='black')

ax5.set_ylabel('Score', fontsize=12, fontweight='bold')
ax5.set_title('Macro Metrics Comparison', fontsize=13, fontweight='bold')
ax5.set_xticks(x_metrics)
ax5.set_xticklabels(metrics, fontsize=11)
ax5.set_ylim(0.8, 1.0)
ax5.legend(fontsize=9)
ax5.grid(axis='y', alpha=0.3)

# ============================================================
# Add overall title and info
# ============================================================
fig.suptitle('PHASE 2 COMPLETE ANALYSIS - Tamil Dialect Classification\nClassical ML vs Deep Learning',
             fontsize=18, fontweight='bold', y=0.995)

# Add footer with key insight
footer_text = ('Key Finding: SVM (94.17% F1) outperforms CNN (89.06%) and CNN+BiLSTM (85.85%)\n'
               'Reason: Limited dataset size (5,134 samples) favors classical ML over deep learning\n'
               'Generated: January 21, 2026')
fig.text(0.5, 0.01, footer_text, ha='center', fontsize=10, 
         style='italic', bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.3))

plt.tight_layout()
plt.savefig('phase2_results/phase2_complete_comparison.png', dpi=300, bbox_inches='tight')
print("✅ Visualization saved: phase2_results/phase2_complete_comparison.png")
plt.close()

# ============================================================
# Create a simpler summary chart for presentations
# ============================================================
fig2, ax = plt.subplots(figsize=(10, 6))

models_short = ['SVM', 'CNN', 'CNN+BiLSTM']
f1_scores_short = [94.17, 89.06, 85.85]
colors_short = ['#2ecc71', '#3498db', '#e74c3c']

bars = ax.bar(models_short, f1_scores_short, color=colors_short, alpha=0.8, 
              edgecolor='black', linewidth=2.5, width=0.6)

ax.set_ylabel('Macro F1-Score (%)', fontsize=14, fontweight='bold')
ax.set_xlabel('Model', fontsize=14, fontweight='bold')
ax.set_title('Tamil Dialect Classification - Model Performance\n(Phase 1 & Phase 2 Results)',
             fontsize=16, fontweight='bold', pad=20)
ax.set_ylim(80, 100)
ax.grid(axis='y', alpha=0.3, linestyle='--')

# Add value labels
for bar, score in zip(bars, f1_scores_short):
    height = bar.get_height()
    ax.text(bar.get_x() + bar.get_width()/2., height + 0.5,
            f'{score:.2f}%',
            ha='center', va='bottom', fontsize=15, fontweight='bold')

# Add annotation
ax.annotate('Best Model', xy=(0, 94.17), xytext=(0.5, 96),
            arrowprops=dict(arrowstyle='->', color='green', lw=2),
            fontsize=12, fontweight='bold', color='green')

plt.tight_layout()
plt.savefig('phase2_results/phase2_summary_chart.png', dpi=300, bbox_inches='tight')
print("✅ Summary chart saved: phase2_results/phase2_summary_chart.png")
plt.close()

print("\n✅ ALL VISUALIZATIONS GENERATED SUCCESSFULLY!")
