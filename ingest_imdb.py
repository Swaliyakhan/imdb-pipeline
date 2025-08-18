import os
import pandas as pd
from google.cloud import storage

# ----- Project Configuration -----
GCP_PROJECT = "imdb-nasa-pipeline"
GCS_RAW_BUCKET = "imdb-nasa-pipeline-imdb-raw"

# ----- Local IMDB Data -----
DATA_DIR = os.path.expanduser("~/imdb-pipeline/data")
FILES = [
    "name.basics.tsv",
    "title.basics.tsv",
    "title.crew.tsv",
    "title.episode.tsv"
]

# ----- Step 1: Optional Processing -----
# Example: convert TSV to Parquet for easier analysis
processed_files = []
for file in FILES:
    tsv_path = os.path.join(DATA_DIR, file)
    df = pd.read_csv(tsv_path, sep="\t", dtype=str, na_values="\\N")
    
    parquet_file = file.replace(".tsv", ".parquet")
    parquet_path = os.path.join(DATA_DIR, parquet_file)
    df.to_parquet(parquet_path, index=False)
    processed_files.append(parquet_path)
    print(f"Processed {file} -> {parquet_file}")

# ----- Step 2: Upload to GCS -----
client = storage.Client(project=GCP_PROJECT)
bucket = client.bucket(GCS_RAW_BUCKET)

# Upload both raw TSV and processed Parquet files
for file in FILES + [os.path.basename(f) for f in processed_files]:
    local_path = os.path.join(DATA_DIR, file) if file.endswith(".tsv") else os.path.join(DATA_DIR, file)
    blob = bucket.blob(file)
    blob.upload_from_filename(local_path)
    print(f"Uploaded {file} to gs://{GCS_RAW_BUCKET}/{file}")

print("IMDB ingestion completed successfully!")
