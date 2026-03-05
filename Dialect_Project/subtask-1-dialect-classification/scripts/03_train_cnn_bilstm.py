import numpy as np
import os
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, confusion_matrix
import seaborn as sns
import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import (
    Conv2D, BatchNormalization, MaxPooling2D, Dropout,
    Reshape, Bidirectional, LSTM,
    Dense, Input
)
from tensorflow.keras.callbacks import EarlyStopping, ReduceLROnPlateau, ModelCheckpoint
from tensorflow.keras.utils import to_categorical

# ============================================================
# CONFIG
# ============================================================
FEATURES_PATH = "phase2_features/X_mel_spec.npy"
LABELS_PATH = "phase2_features/y.npy"

MODEL_DIR = "phase2_models"
RESULTS_DIR = "phase2_results"

os.makedirs(MODEL_DIR, exist_ok=True)
os.makedirs(RESULTS_DIR, exist_ok=True)

NUM_CLASSES = 4
BATCH_SIZE = 16
EPOCHS = 50

# ============================================================
# LOAD DATA
# ============================================================
print("\n📂 Loading features...")
X = np.load(FEATURES_PATH)      # (N, 128, 300, 1)
y = np.load(LABELS_PATH)        # integer labels

print(f"✓ Feature shape: {X.shape}")
print(f"✓ Labels shape: {y.shape}")

y_cat = to_categorical(y, NUM_CLASSES)

X_train, X_val, y_train, y_val = train_test_split(
    X, y_cat, test_size=0.2, stratify=y, random_state=42
)

print(f"✓ Train shape: {X_train.shape}")
print(f"✓ Val shape: {X_val.shape}")

# ============================================================
# MODEL: CNN + BiLSTM
# ============================================================
print("\n🏗️ Building CNN + BiLSTM model...")

model = Sequential([
    Input(shape=(128, 300, 1)),

    Conv2D(32, (3, 3), activation='relu', padding='same'),
    BatchNormalization(),
    MaxPooling2D((2, 2)),
    Dropout(0.3),

    Conv2D(64, (3, 3), activation='relu', padding='same'),
    BatchNormalization(),
    MaxPooling2D((2, 2)),
    Dropout(0.3),

    Conv2D(128, (3, 3), activation='relu', padding='same'),
    BatchNormalization(),
    MaxPooling2D((2, 2)),
    Dropout(0.3),

    # Convert CNN output → sequence
    Reshape((37, 128 * 16)),

    Bidirectional(LSTM(128, return_sequences=False)),
    Dropout(0.4),

    Dense(128, activation='relu'),
    Dropout(0.4),

    Dense(NUM_CLASSES, activation='softmax')
])

model.compile(
    optimizer='adam',
    loss='categorical_crossentropy',
    metrics=['accuracy']
)

model.summary()

# ============================================================
# CALLBACKS
# ============================================================
callbacks = [
    EarlyStopping(patience=10, restore_best_weights=True),
    ReduceLROnPlateau(patience=5, factor=0.5, verbose=1),
    ModelCheckpoint(
        filepath=os.path.join(MODEL_DIR, "cnn_bilstm_best.keras"),
        monitor='val_accuracy',
        save_best_only=True
    )
]

# ============================================================
# TRAIN
# ============================================================
print("\n🚀 Training CNN + BiLSTM...")
history = model.fit(
    X_train, y_train,
    validation_data=(X_val, y_val),
    epochs=EPOCHS,
    batch_size=BATCH_SIZE,
    callbacks=callbacks,
    verbose=1
)

# ============================================================
# SAVE FINAL MODEL
# ============================================================
model.save(os.path.join(MODEL_DIR, "cnn_bilstm_final.keras"))

# ============================================================
# EVALUATION
# ============================================================
print("\n📈 Evaluating model...")
y_pred = np.argmax(model.predict(X_val), axis=1)
y_true = np.argmax(y_val, axis=1)

# Calculate macro metrics
from sklearn.metrics import precision_recall_fscore_support
precision, recall, f1, support = precision_recall_fscore_support(
    y_true, y_pred, average='macro'
)

print(f"\n{'='*70}")
print("PHASE 2B - CNN + BiLSTM MODEL RESULTS")
print('='*70)
print(f"Macro Precision: {precision:.4f}")
print(f"Macro Recall:    {recall:.4f}")
print(f"Macro F1-Score:  {f1:.4f}")
print()

report = classification_report(
    y_true, y_pred,
    target_names=["Central", "Northern", "Southern", "Western"],
    digits=4
)

print(report)

# Save results
with open(os.path.join(RESULTS_DIR, "phase2_cnn_bilstm_results.txt"), "w") as f:
    f.write("="*70 + "\n")
    f.write("PHASE 2B - CNN + BiLSTM MODEL RESULTS\n")
    f.write("="*70 + "\n\n")
    f.write("Model: CNN + BiLSTM on Mel Spectrograms\n")
    f.write(f"Input shape: {X.shape[1:]}\n")
    f.write(f"Total parameters: {model.count_params():,}\n\n")
    f.write(f"Training samples: {len(X_train)}\n")
    f.write(f"Validation samples: {len(X_val)}\n\n")
    f.write("-"*70 + "\n")
    f.write(f"Macro Precision: {precision:.4f}\n")
    f.write(f"Macro Recall:    {recall:.4f}\n")
    f.write(f"Macro F1-Score:  {f1:.4f}\n\n")
    f.write(report)
    f.write("\n\nConfusion Matrix:\n")
    f.write(str(confusion_matrix(y_true, y_pred)))
    f.write("\n" + "="*70 + "\n")

# Confusion Matrix
cm = confusion_matrix(y_true, y_pred)
plt.figure(figsize=(8, 6))
sns.heatmap(
    cm, annot=True, fmt="d",
    xticklabels=["Central", "Northern", "Southern", "Western"],
    yticklabels=["Central", "Northern", "Southern", "Western"],
    cmap="Blues"
)
plt.title("CNN + BiLSTM Confusion Matrix", fontsize=14, fontweight='bold')
plt.ylabel("True Label", fontsize=12)
plt.xlabel("Predicted Label", fontsize=12)
plt.tight_layout()
plt.savefig(os.path.join(RESULTS_DIR, "confusion_matrix_cnn_bilstm.png"), dpi=150)
plt.close()

print("\n✅ CNN + BiLSTM TRAINING COMPLETE")
print(f"✓ Best model saved: {MODEL_DIR}/cnn_bilstm_best.keras")
print(f"✓ Results saved: {RESULTS_DIR}/phase2_cnn_bilstm_results.txt")
print(f"✓ Confusion matrix: {RESULTS_DIR}/confusion_matrix_cnn_bilstm.png")
