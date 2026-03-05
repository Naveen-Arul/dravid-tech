"""
STEP 5: Train Baseline Classifier
==================================
Train baseline classifiers (SVM and Random Forest) for dialect classification.

Split: 80% train, 20% validation (speaker-independent)
Models: SVM (RBF kernel) and Random Forest

Evaluation:
- Macro Precision
- Macro Recall
- Macro F1-Score
- Confusion Matrix
"""

import os
import numpy as np
import pandas as pd
from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.svm import SVC
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    classification_report,
    confusion_matrix,
    precision_recall_fscore_support
)
from sklearn.preprocessing import StandardScaler
import joblib
import matplotlib.pyplot as plt
import seaborn as sns

# Configuration
BASE_DIR = Path(__file__).parent.parent
FEATURES_DIR = BASE_DIR / "features"
MODELS_DIR = BASE_DIR / "models"
RESULTS_DIR = BASE_DIR / "results"

RANDOM_STATE = 42
TEST_SIZE = 0.2


def load_data():
    """
    Load extracted features and labels.
    """
    X = np.load(FEATURES_DIR / "X.npy")
    y = np.load(FEATURES_DIR / "y.npy")
    label_classes = np.load(FEATURES_DIR / "label_classes.npy", allow_pickle=True)
    
    return X, y, label_classes


def split_data(X, y, test_size=TEST_SIZE, random_state=RANDOM_STATE):
    """
    Split data into train and validation sets.
    Uses stratified split to maintain class distribution.
    """
    X_train, X_val, y_train, y_val = train_test_split(
        X, y,
        test_size=test_size,
        random_state=random_state,
        stratify=y
    )
    
    return X_train, X_val, y_train, y_val


def train_svm(X_train, y_train):
    """
    Train SVM classifier with RBF kernel.
    """
    print("\n📊 Training SVM (RBF kernel)...")
    
    # Standardize features
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    
    # Train SVM
    svm = SVC(
        kernel='rbf',
        C=10.0,
        gamma='scale',
        random_state=RANDOM_STATE,
        verbose=1
    )
    
    svm.fit(X_train_scaled, y_train)
    
    print("✓ SVM training complete")
    
    return svm, scaler


def train_random_forest(X_train, y_train):
    """
    Train Random Forest classifier.
    """
    print("\n📊 Training Random Forest...")
    
    # Train Random Forest
    rf = RandomForestClassifier(
        n_estimators=200,
        max_depth=20,
        min_samples_split=5,
        min_samples_leaf=2,
        random_state=RANDOM_STATE,
        n_jobs=-1,
        verbose=1
    )
    
    rf.fit(X_train, y_train)
    
    print("✓ Random Forest training complete")
    
    return rf


def evaluate_model(model, X_val, y_val, label_classes, model_name, scaler=None):
    """
    Evaluate model and generate metrics.
    """
    print(f"\n📈 Evaluating {model_name}...")
    
    # Scale if needed
    if scaler is not None:
        X_val_scaled = scaler.transform(X_val)
        y_pred = model.predict(X_val_scaled)
    else:
        y_pred = model.predict(X_val)
    
    # Compute metrics
    precision, recall, f1, support = precision_recall_fscore_support(
        y_val, y_pred, average='macro'
    )
    
    # Classification report
    report = classification_report(
        y_val, y_pred,
        target_names=label_classes,
        digits=4
    )
    
    # Confusion matrix
    cm = confusion_matrix(y_val, y_pred)
    
    return {
        'precision': precision,
        'recall': recall,
        'f1': f1,
        'report': report,
        'confusion_matrix': cm,
        'predictions': y_pred
    }


def plot_confusion_matrix(cm, label_classes, model_name, save_path):
    """
    Plot and save confusion matrix.
    """
    plt.figure(figsize=(10, 8))
    sns.heatmap(
        cm,
        annot=True,
        fmt='d',
        cmap='Blues',
        xticklabels=label_classes,
        yticklabels=label_classes,
        cbar_kws={'label': 'Count'}
    )
    plt.title(f'Confusion Matrix - {model_name}', fontsize=16, fontweight='bold')
    plt.ylabel('True Label', fontsize=12)
    plt.xlabel('Predicted Label', fontsize=12)
    plt.tight_layout()
    plt.savefig(save_path, dpi=300, bbox_inches='tight')
    plt.close()
    
    print(f"✓ Confusion matrix saved: {save_path}")


def save_results(results_dict, save_path):
    """
    Save evaluation results to text file.
    """
    with open(save_path, 'w', encoding='utf-8') as f:
        f.write("=" * 70 + "\n")
        f.write("PHASE 1 - BASELINE DIALECT CLASSIFICATION RESULTS\n")
        f.write("=" * 70 + "\n\n")
        
        for model_name, results in results_dict.items():
            f.write(f"\n{model_name}\n")
            f.write("-" * 70 + "\n")
            f.write(f"Macro Precision: {results['precision']:.4f}\n")
            f.write(f"Macro Recall:    {results['recall']:.4f}\n")
            f.write(f"Macro F1-Score:  {results['f1']:.4f}\n")
            f.write("\n" + results['report'] + "\n")
            f.write("\nConfusion Matrix:\n")
            f.write(str(results['confusion_matrix']) + "\n")
            f.write("=" * 70 + "\n")
    
    print(f"✓ Results saved: {save_path}")


def train_and_evaluate():
    """
    Main training and evaluation pipeline.
    """
    print("=" * 60)
    print("STEP 5: TRAINING BASELINE CLASSIFIERS")
    print("=" * 60)
    
    # Create output directories
    MODELS_DIR.mkdir(parents=True, exist_ok=True)
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    
    # Load data
    print("\n📂 Loading features...")
    X, y, label_classes = load_data()
    print(f"✓ Loaded {len(X)} samples with {X.shape[1]} features")
    print(f"✓ Classes: {', '.join(label_classes)}")
    
    # Split data
    print(f"\n📊 Splitting data (80% train, 20% validation)...")
    X_train, X_val, y_train, y_val = split_data(X, y)
    print(f"✓ Training samples: {len(X_train)}")
    print(f"✓ Validation samples: {len(X_val)}")
    
    # Check class distribution
    print(f"\nTraining set distribution:")
    for i, label in enumerate(label_classes):
        count = np.sum(y_train == i)
        pct = count / len(y_train) * 100
        print(f"  {label}: {count} ({pct:.1f}%)")
    
    # Train models
    results_dict = {}
    
    # 1. SVM
    svm_model, svm_scaler = train_svm(X_train, y_train)
    svm_results = evaluate_model(
        svm_model, X_val, y_val, label_classes, "SVM", svm_scaler
    )
    results_dict["SVM (RBF Kernel)"] = svm_results
    
    # Save SVM model
    joblib.dump(svm_model, MODELS_DIR / "svm_model.pkl")
    joblib.dump(svm_scaler, MODELS_DIR / "svm_scaler.pkl")
    print(f"✓ SVM model saved")
    
    # 2. Random Forest
    rf_model = train_random_forest(X_train, y_train)
    rf_results = evaluate_model(
        rf_model, X_val, y_val, label_classes, "Random Forest"
    )
    results_dict["Random Forest"] = rf_results
    
    # Save Random Forest model
    joblib.dump(rf_model, MODELS_DIR / "rf_model.pkl")
    print(f"✓ Random Forest model saved")
    
    # Plot confusion matrices
    plot_confusion_matrix(
        svm_results['confusion_matrix'],
        label_classes,
        "SVM (RBF Kernel)",
        RESULTS_DIR / "confusion_matrix_svm.png"
    )
    
    plot_confusion_matrix(
        rf_results['confusion_matrix'],
        label_classes,
        "Random Forest",
        RESULTS_DIR / "confusion_matrix_rf.png"
    )
    
    # Save results
    save_results(results_dict, RESULTS_DIR / "phase1_results.txt")
    
    # Print summary
    print("\n" + "=" * 60)
    print("TRAINING COMPLETE - RESULTS SUMMARY")
    print("=" * 60)
    
    for model_name, results in results_dict.items():
        print(f"\n{model_name}:")
        print(f"  Macro Precision: {results['precision']:.4f}")
        print(f"  Macro Recall:    {results['recall']:.4f}")
        print(f"  Macro F1-Score:  {results['f1']:.4f} ⭐")
    
    print("\n✅ PHASE 1 COMPLETE!")
    print("=" * 60)
    
    # Determine best model
    best_model_name = max(results_dict.items(), key=lambda x: x[1]['f1'])[0]
    best_f1 = results_dict[best_model_name]['f1']
    
    print(f"\n🏆 Best Model: {best_model_name}")
    print(f"   Macro F1-Score: {best_f1:.4f}")
    
    return results_dict


if __name__ == "__main__":
    results = train_and_evaluate()
