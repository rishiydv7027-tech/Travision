# ml/train.py
import os
import glob
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import joblib

# Paths
PROCESSED_DIR = os.path.join("data", "processed")
MODEL_PATH = os.path.join("ml", "model.pkl")

# Collect all processed CSVs
files = glob.glob(os.path.join(PROCESSED_DIR, "*.csv"))

if not files:
    print("⚠️ No processed data found. Run data/preprocess.py first.")
    exit()

print(f"📂 Found {len(files)} processed file(s).")

# Combine all data
df_list = [pd.read_csv(f) for f in files]
data = pd.concat(df_list, ignore_index=True)
print("✅ Combined all processed data.")
print("Rows:", len(data))

# Check columns
print("Columns found:", list(data.columns))

# --- Feature & label setup (example) ---
# Note: since our sample CSV doesn't have 'label', we'll create dummy ones for now
if 'label' not in data.columns:
    print("⚠️ No 'label' column found. Creating dummy labels for test training.")
    data['label'] = [0 if i % 2 == 0 else 1 for i in range(len(data))]

# Select features (for demo we'll use speed)
if 'speed' not in data.columns:
    print("⚠️ No 'speed' column found. Creating dummy feature.")
    data['speed'] = range(len(data))

X = data[['speed']]
y = data['label']

# Split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train RandomForest
print("\n🌲 Training RandomForest model...")
model = RandomForestClassifier(n_estimators=50, random_state=42)
model.fit(X_train, y_train)

# Evaluate
preds = model.predict(X_test)
acc = accuracy_score(y_test, preds)
print(f"✅ Model trained successfully with accuracy: {acc:.2f}")

# Save model
os.makedirs("ml", exist_ok=True)
joblib.dump(model, MODEL_PATH)
print(f"💾 Model saved at: {MODEL_PATH}")
