import pandas as pd
from google.cloud import bigquery

# Load cleaned data
df = pd.read_parquet("nasa_donki_cleaned.parquet")

# Init BigQuery client
client = bigquery.Client()

# Dataset and table IDs
dataset_id = "nasa_dataset"
table_id = f"{client.project}.{dataset_id}.donki_cleaned"

# Create dataset if not exists
dataset = bigquery.Dataset(f"{client.project}.{dataset_id}")
dataset.location = "US"
client.create_dataset(dataset, exists_ok=True)

# Load dataframe into BigQuery
job = client.load_table_from_dataframe(df, table_id)
job.result()

print(f"{len(df)} NASA rows uploaded to BigQuery table {table_id}")
