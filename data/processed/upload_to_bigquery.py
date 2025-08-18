from google.cloud import bigquery
import pandas as pd

# ==== CONFIGURE ====
PROJECT_ID = "imdb-nasa-pipeline"    # your project
DATASET_ID = "imdb_dataset"          # dataset in BigQuery
TABLE_ID = "movies_with_directors_cleaned"
FILE_PATH = "movies_with_directors_cleaned.parquet"
# ===================

# Init client
client = bigquery.Client(project=PROJECT_ID)

# Load cleaned parquet into DataFrame
df = pd.read_parquet(FILE_PATH)
print(f"Loaded {len(df)} rows from {FILE_PATH}")

# Ensure dataset exists
dataset_ref = bigquery.Dataset(f"{PROJECT_ID}.{DATASET_ID}")
try:
    client.get_dataset(dataset_ref)
    print(f"Dataset {DATASET_ID} already exists.")
except Exception:
    client.create_dataset(dataset_ref)
    print(f"Dataset {DATASET_ID} created.")

# Table reference
table_ref = f"{PROJECT_ID}.{DATASET_ID}.{TABLE_ID}"

# Upload config
job_config = bigquery.LoadJobConfig(write_disposition="WRITE_TRUNCATE")

# Upload
job = client.load_table_from_dataframe(df, table_ref, job_config=job_config)
job.result()

print(f"{job.output_rows} rows loaded into {table_ref}")
