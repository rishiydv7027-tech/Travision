# data/preprocess.py
import pandas as pd
import os
import glob
from datetime import datetime

RAW_DIR = os.path.join("data", "raw")
PROCESSED_DIR = os.path.join("data", "processed")
LOG_PATH = os.path.join("data", "processing_log.txt")

os.makedirs(PROCESSED_DIR, exist_ok=True)

def clean_dataframe(df: pd.DataFrame) -> pd.DataFrame:
    """Clean a dataframe safely depending on columns available."""
    # Drop duplicates
    df = df.drop_duplicates()

    # Remove empty rows if possible
    for col in ["lat", "lon", "timestamp"]:
        if col in df.columns:
            df = df.dropna(subset=[col])

    # Filter invalid coordinates
    if {"lat", "lon"} <= set(df.columns):
        df = df[(df["lat"].between(-90, 90)) & (df["lon"].between(-180, 180))]

    # Filter speed if available
    if "speed" in df.columns:
        df = df[(df["speed"] >= 0) & (df["speed"] <= 200)]

    return df

def main():
    csv_files = glob.glob(os.path.join(RAW_DIR, "*.csv"))
    total_input_rows = 0
    total_output_rows = 0
    processed_files = 0

    log_lines = []
    start_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_lines.append(f"\n=== Data Preprocessing Run at {start_time} ===\n")

    if not csv_files:
        print("⚠️ No CSV files found in data/raw/. Please add raw data first.")
        log_lines.append("No CSV files found.\n")
    else:
        for f in csv_files:
            print(f"\n📂 Processing file:", f)
            try:
                df = pd.read_csv(f)
                total_input_rows += len(df)

                cleaned_df = clean_dataframe(df)
                out_path = os.path.join(PROCESSED_DIR, os.path.basename(f))
                cleaned_df.to_csv(out_path, index=False)
                processed_files += 1
                total_output_rows += len(cleaned_df)

                msg = f"✅ {os.path.basename(f)} cleaned → {len(cleaned_df)} rows saved"
                print(msg)
                log_lines.append(msg + "\n")

            except Exception as e:
                err = f"❌ Error processing {f}: {e}"
                print(err)
                log_lines.append(err + "\n")

    # Summary
    summary = (
        f"\nProcessed files: {processed_files}\n"
        f"Total input rows: {total_input_rows}\n"
        f"Total cleaned rows: {total_output_rows}\n"
    )
    print(summary)
    log_lines.append(summary)

    # Save to log file
    with open(LOG_PATH, "a", encoding="utf-8") as logf:
        logf.writelines(log_lines)

    print(f"📝 Log saved to {LOG_PATH}")

if __name__ == "__main__":
    main()
