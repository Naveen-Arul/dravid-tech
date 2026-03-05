"""
PHASE 2 - STEP 2: Train CNN Model
==================================
Build and train CNN model on Mel Spectrograms for dialect classification.

Model: 2D CNN for spectrogram processing
Input: (n_mels, time_frames, 1)
Output: 4 classes (dialects)
"""

import os
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    classification_report,
    confusion_matrix,
    precision_recall_fscore_support
)

# TensorFlow/Keras imports
try:
    import tensorflow as tf
    from tensorflow import keras
    from tensorflow.keras import layers, models
    from tensorflow.keras.callbacks import EarlyStopping, ModelCheckpoint, ReduceLROnPlateau
    FRAMEWORK = "tensorflow"
except ImportError:
    print("TensorFlow not found. Please install: pip install tensorflow")
    exit(1)

# Configuration
BASE_DIR = Path(__file__).parent.parent
FEATURES_DIR = BASE_DIR / "phase2_features"
MODELS_DIR = BASE_DIR / "phase2_models"
RESULTS_DIR = BASE_DIR / "phase2_results"

RANDOM_STATE = 42
TEST_SIZE = 0.2
BATCH_SIZE = 32
EPOCHS = 50


def load_data():
    """Load mel spectrogram features and labels."""
    X = np.load(FEATURES_DIR / "X_mel_spec.npy")
    y = np.load(FEATURES_DIR / "y.npy")
    label_classes = np.load(FEATURES_DIR / "label_classes.npy", allow_pickle=True)
    
    return X, y, label_classes


def build_cnn_model(input_shape, num_classes):
    """
    Build CNN model for mel spectrogram classification.
    
    Architecture:
    - Conv2D layers for spectral-temporal pattern extraction
    - MaxPooling for dimensionality reduction
    - Batch Normalization for stable training
    - Dropout for regularization
    - Dense layers for classification
    """
    model = models.Sequential([
        # Block 1
        layers.Conv2D(32, (3, 3), activation='relu', padding='same',
                     input_shape=input_shape, name='conv1'),
        layers.BatchNormalization(),
        layers.MaxPooling2D((2, 2)),
        layers.Dropout(0.25),
        
        # Block 2
        layers.Conv2D(64, (3, 3), activation='relu', padding='same', name='conv2'),
        layers.BatchNormalization(),
        layers.MaxPooling2D((2, 2)),
        layers.Dropout(0.25),
        
        # Block 3
        layers.Conv2D(128, (3, 3), activation='relu', padding='same', name='conv3'),
        layers.BatchNormalization(),
        layers.MaxPooling2D((2, 2)),
        layers.Dropout(0.3),
        
        # Block 4
        layers.Conv2D(256, (3, 3), activation='relu', padding='same', name='conv4'),
        layers.BatchNormalization(),
        layers.GlobalAveragePooling2D(),
        
        # Dense layers
        layers.Dense(128, activation='relu'),
        layers.Dropout(0.5),
        layers.Dense(64, activation='relu'),
        layers.Dropout(0.3),
        
        # Output layer
        layers.Dense(num_classes, activation='softmax', name='output')
    ])
    
    return model


def plot_training_history(history, save_path):
    """Plot training and validation metrics."""
    fig, axes = plt.subplots(1, 2, figsize=(15, 5))
    
    # Plot loss
    axes[0].plot(history.history['loss'], label='Training Loss', linewidth=2)
    axes[0].plot(history.history['val_loss'], label='Validation Loss', linewidth=2)
    axes[0].set_title('Model Loss', fontsize=14, fontweight='bold')
    axes[0].set_xlabel('Epoch')
    axes[0].set_ylabel('Loss')
    axes[0].legend()
    axes[0].grid(True, alpha=0.3)
    
    # Plot accuracy
    axes[1].plot(history.history['accuracy'], label='Training Accuracy', linewidth=2)
    axes[1].plot(history.history['val_accuracy'], label='Validation Accuracy', linewidth=2)
    axes[1].set_title('Model Accuracy', fontsize=14, fontweight='bold')
    axes[1].set_xlabel('Epoch')
    axes[1].set_ylabel('Accuracy')
    axes[1].legend()
    axes[1].grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig(save_path, dpi=300, bbox_inches='tight')
    plt.close()
    
    print(f"✓ Training history saved: {save_path}")


def plot_confusion_matrix(cm, label_classes, save_path):
    """Plot and save confusion matrix."""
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
    plt.title('Confusion Matrix - CNN Model', fontsize=16, fontweight='bold')
    plt.ylabel('True Label', fontsize=12)
    plt.xlabel('Predicted Label', fontsize=12)
    plt.tight_layout()
    plt.savefig(save_path, dpi=300, bbox_inches='tight')
    plt.close()
    
    print(f"✓ Confusion matrix saved: {save_path}")


def train_and_evaluate():
    """Main training and evaluation pipeline."""
    print("=" * 60)
    print("PHASE 2 - STEP 2: TRAINING CNN MODEL")
    print("=" * 60)
    
    # Set random seeds for reproducibility
    np.random.seed(RANDOM_STATE)
    tf.random.set_seed(RANDOM_STATE)
    
    # Create output directories
    MODELS_DIR.mkdir(parents=True, exist_ok=True)
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    
    # Load data
    print("\n📂 Loading mel spectrogram features...")
    X, y, label_classes = load_data()
    print(f"✓ Loaded {len(X)} samples")
    print(f"✓ Feature shape: {X.shape}")
    print(f"✓ Classes: {', '.join(label_classes)}")
    
    # Split data (same split as Phase 1 for fair comparison)
    print(f"\n📊 Splitting data (80% train, 20% validation)...")
    X_train, X_val, y_train, y_val = train_test_split(
        X, y,
        test_size=TEST_SIZE,
        random_state=RANDOM_STATE,
        stratify=y
    )
    
    print(f"✓ Training samples: {len(X_train)}")
    print(f"✓ Validation samples: {len(X_val)}")
    
    # Convert labels to categorical
    num_classes = len(label_classes)
    y_train_cat = keras.utils.to_categorical(y_train, num_classes)
    y_val_cat = keras.utils.to_categorical(y_val, num_classes)
    
    # Check class distribution
    print(f"\nTraining set distribution:")
    for i, label in enumerate(label_classes):
        count = np.sum(y_train == i)
        pct = count / len(y_train) * 100
        print(f"  {label}: {count} ({pct:.1f}%)")
    
    # Build model
    print(f"\n🏗️ Building CNN model...")
    input_shape = X_train.shape[1:]  # (n_mels, time_frames, 1)
    model = build_cnn_model(input_shape, num_classes)
    
    # Compile model
    model.compile(
        optimizer=keras.optimizers.Adam(learning_rate=0.001),
        loss='categorical_crossentropy',
        metrics=['accuracy']
    )
    
    # Model summary
    print(f"\n📋 Model Architecture:")
    model.summary()
    
    total_params = model.count_params()
    print(f"\n✓ Total parameters: {total_params:,}")
    
    # Callbacks
    callbacks = [
        EarlyStopping(
            monitor='val_loss',
            patience=10,
            restore_best_weights=True,
            verbose=1
        ),
        ModelCheckpoint(
            MODELS_DIR / "cnn_best_model.h5",
            monitor='val_accuracy',
            save_best_only=True,
            verbose=1
        ),
        ReduceLROnPlateau(
            monitor='val_loss',
            factor=0.5,
            patience=5,
            min_lr=1e-6,
            verbose=1
        )
    ]
    
    # Train model
    print(f"\n🚀 Training CNN model...")
    print(f"Batch size: {BATCH_SIZE}")
    print(f"Max epochs: {EPOCHS}")
    print(f"Early stopping: patience 10\n")
    
    history = model.fit(
        X_train, y_train_cat,
        batch_size=BATCH_SIZE,
        epochs=EPOCHS,
        validation_data=(X_val, y_val_cat),
        callbacks=callbacks,
        verbose=1
    )
    
    # Save final model
    model.save(MODELS_DIR / "cnn_final_model.h5")
    print(f"\n✓ Model saved: {MODELS_DIR / 'cnn_final_model.h5'}")
    
    # Plot training history
    plot_training_history(history, RESULTS_DIR / "training_history_cnn.png")
    
    # Evaluate on validation set
    print(f"\n📈 Evaluating CNN model...")
    y_pred_probs = model.predict(X_val, verbose=0)
    y_pred = np.argmax(y_pred_probs, axis=1)
    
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
    
    # Plot confusion matrix
    plot_confusion_matrix(cm, label_classes, RESULTS_DIR / "confusion_matrix_cnn.png")
    
    # Save results
    results_file = RESULTS_DIR / "phase2_cnn_results.txt"
    with open(results_file, 'w', encoding='utf-8') as f:
        f.write("=" * 70 + "\n")
        f.write("PHASE 2 - CNN MODEL RESULTS\n")
        f.write("=" * 70 + "\n\n")
        f.write(f"Model: 2D CNN on Mel Spectrograms\n")
        f.write(f"Input shape: {input_shape}\n")
        f.write(f"Total parameters: {total_params:,}\n\n")
        f.write(f"Training samples: {len(X_train)}\n")
        f.write(f"Validation samples: {len(X_val)}\n\n")
        f.write("-" * 70 + "\n")
        f.write(f"Macro Precision: {precision:.4f}\n")
        f.write(f"Macro Recall:    {recall:.4f}\n")
        f.write(f"Macro F1-Score:  {f1:.4f}\n\n")
        f.write(report + "\n")
        f.write("\nConfusion Matrix:\n")
        f.write(str(cm) + "\n")
        f.write("=" * 70 + "\n")
    
    print(f"✓ Results saved: {results_file}")
    
    # Summary
    print("\n" + "=" * 60)
    print("TRAINING COMPLETE - CNN RESULTS")
    print("=" * 60)
    print(f"\nCNN Model:")
    print(f"  Macro Precision: {precision:.4f}")
    print(f"  Macro Recall:    {recall:.4f}")
    print(f"  Macro F1-Score:  {f1:.4f} ⭐")
    
    # Compare with Phase 1
    phase1_f1 = 0.9417
    improvement = f1 - phase1_f1
    print(f"\n📊 Comparison with Phase 1 Baseline:")
    print(f"  Phase 1 (SVM):   {phase1_f1:.4f}")
    print(f"  Phase 2 (CNN):   {f1:.4f}")
    print(f"  Difference:      {improvement:+.4f}")
    
    if improvement > 0:
        print(f"  ✅ Improvement of {improvement*100:.2f}%!")
    elif abs(improvement) < 0.01:
        print(f"  ≈ Comparable performance")
    else:
        print(f"  ⚠ Baseline stronger (see analysis)")
    
    print("\n✅ PHASE 2 CNN COMPLETE!")
    print("=" * 60)
    
    return history, f1


if __name__ == "__main__":
    history, f1_score = train_and_evaluate()
    print(f"\nNext step: Compare results and optionally train CNN+BiLSTM")
