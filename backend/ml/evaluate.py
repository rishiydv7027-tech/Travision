# ml/evaluate.py
import os
import glob
import pandas as pd
import joblib
from sklearn.metrics import accuracy_score, classification_report

PROCESSED_DIR = os.path.join("data", "processed")
MODEL_PATH = os.path.join("ml", "model.pkl")

# --- Check model availability ---
if not os.path.exists(MODEL_PATH):
    print("❌ model.pkl not found. Run ml/train.py first.")
    exit()

# --- Load model ---
model = joblib.load(MODEL_PATH)
print("✅ Model loaded successfully.")

# --- Load processed data ---
files = glob.glob(os.path.join(PROCESSED_DIR, "*.csv"))
if not files:
    print("⚠️ No processed files found. Run data/preprocess.py first.")
    exit()

df_list = [pd.read_csv(f) for f in files]
data = pd.concat(df_list, ignore_index=True)
print(f"📂 Loaded {len(data)} rows from processed data.")

# --- Handle missing columns ---
if "speed" not in data.columns:
    print("⚠️ No 'speed' column found. Cannot evaluate.")
    exit()
if "label" not in data.columns:
    print("⚠️ No 'label' column found. Creating dummy labels (0/1).")
    data["label"] = [0 if i % 2 == 0 else 1 for i in range(len(data))]

# --- Evaluate model ---
X = data[["speed"]]
y_true = data["label"]
y_pred = model.predict(X)

acc = accuracy_score(y_true, y_pred)
print(f"\n✅ Evaluation complete. Accuracy: {acc:.2f}\n")

print("📊 Classification Report:")
print(classification_report(y_true, y_pred, zero_division=0))
