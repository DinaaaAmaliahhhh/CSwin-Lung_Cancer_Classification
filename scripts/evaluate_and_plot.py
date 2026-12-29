import json
import os
import yaml
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.metrics import classification_report, confusion_matrix

with open("config.yaml", "r") as f:
    cfg = yaml.safe_load(f)

results_dir = cfg["paths"]["results_dir"]
figures_dir = cfg["paths"]["figures_dir"]
os.makedirs(figures_dir, exist_ok=True)

with open(os.path.join(results_dir, "history.json")) as f:
    history = json.load(f)

df_pred = pd.read_csv(os.path.join(results_dir, "test_predictions.csv"))
with open(os.path.join(results_dir, "metrics.json")) as f:
    meta = json.load(f)

class_names = meta["class_names"]
y_true = df_pred["y_true"].values
y_pred = df_pred["y_pred"].values

# 1. Accuracy Curve
plt.figure(figsize=(7, 4))
plt.plot(history["accuracy"], label="Training Accuracy")
plt.plot(history["val_accuracy"], label="Validation Accuracy")
plt.title("Model Training and Validation Accuracy")
plt.xlabel("Epochs")
plt.ylabel("Accuracy")
plt.legend(loc="lower right")
plt.grid(True)
plt.savefig(os.path.join(figures_dir, "accuracy_curve.png"), bbox_inches="tight", dpi=150)
plt.close()

# 2. Loss Curve
plt.figure(figsize=(7, 4))
plt.plot(history["loss"], label="Training Loss")
plt.plot(history["val_loss"], label="Validation Loss")
plt.title("Model Training and Validation Loss")
plt.xlabel("Epochs")
plt.ylabel("Loss")
plt.legend(loc="upper right")
plt.grid(True)
plt.savefig(os.path.join(figures_dir, "loss_curve.png"), bbox_inches="tight", dpi=150)
plt.close()

# 3. Confusion Matrix Heatmap
cm = confusion_matrix(y_true, y_pred)
plt.figure(figsize=(6, 5))
sns.heatmap(
    cm, annot=True, fmt="d", cmap="Blues",
    xticklabels=class_names, yticklabels=class_names
)
plt.title("Confusion Matrix - C-Swin Model")
plt.ylabel("Actual Classes")
plt.xlabel("Predicted Classes")
plt.savefig(os.path.join(figures_dir, "confusion_matrix.png"), bbox_inches="tight", dpi=150)
plt.close()

# 4. Save classification report table
report = classification_report(y_true, y_pred, target_names=class_names, output_dict=True)
pd.DataFrame(report).transpose().to_csv(os.path.join(results_dir, "classification_report.csv"))

print("Evaluation tables and figures successfully generated.")
