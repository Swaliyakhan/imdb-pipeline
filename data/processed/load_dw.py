import os
import pandas as pd
from google.cloud import bigquery

# ===== CONFIG =====
data_dir = "/home/irti2511/imdb-pipeline/data/processed"
project_id = "imdb-nasa-pipeline"
dataset_id = "imdb_dataset"
fact_file = os.path.join(data_dir, "movies_with_directors_cleaned.parquet")
# ==================

# ---- Step 1: Load cleaned dataset ----
df = pd.read_parquet(fact_file)
df.replace("\\N", pd.NA, inplace=True)
df_cleaned = df.dropna()

# ---- Convert startYear to DATE for BigQuery partitioning ----
df_cleaned['startYear'] = pd.to_numeric(df_cleaned['startYear'], errors='coerce')
df_cleaned = df_cleaned.dropna(subset=['startYear'])
df_cleaned['startYear'] = pd.to_datetime(df_cleaned['startYear'].astype(int).astype(str) + "-01-01")

# ---- Step 2: Create dimension tables ----
# Director dimension
dim_director = df_cleaned[['primaryName']].drop_duplicates().reset_index(drop=True)
dim_director['director_id'] = dim_director.index + 1  # simple surrogate key

# Map director names in fact table to surrogate keys
df_cleaned = df_cleaned.merge(dim_director, left_on='primaryName', right_on='primaryName', how='left')

# Genre dimension
df_cleaned['genres_list'] = df_cleaned['genres'].str.split(',')
dim_genre = df_cleaned.explode('genres_list')[['genres_list']].drop_duplicates().reset_index(drop=True)
dim_genre['genre_id'] = dim_genre.index + 1  # surrogate key

# Map genre names in fact table to IDs (optional, can store as repeated field)
df_cleaned = df_cleaned.explode('genres_list')
df_cleaned = df_cleaned.merge(dim_genre, left_on='genres_list', right_on='genres_list', how='left')

# ---- Step 3: Save fact and dimension tables locally ----
fact_table_file = os.path.join(data_dir, "fact_movies.parquet")
dim_director_file = os.path.join(data_dir, "dim_director.parquet")
dim_genre_file = os.path.join(data_dir, "dim_genre.parquet")

df_cleaned.to_parquet(fact_table_file, index=False)
dim_director.to_parquet(dim_director_file, index=False)
dim_genre.to_parquet(dim_genre_file, index=False)

print("Fact and dimension tables saved locally.")

# ---- Step 4: Upload to BigQuery ----
client = bigquery.Client(project=project_id)

# Fact table with partitioning by startYear and clustering by genre_id and director_id
fact_job_config = bigquery.LoadJobConfig(
    write_disposition="WRITE_TRUNCATE",
    time_partitioning=bigquery.TimePartitioning(
        type_=bigquery.TimePartitioningType.YEAR,
        field="startYear"
    ),
    clustering_fields=["genre_id", "director_id"]
)
fact_table_ref = f"{project_id}.{dataset_id}.fact_movies"
client.load_table_from_dataframe(df_cleaned, fact_table_ref, job_config=fact_job_config).result()
print("Fact table uploaded to BigQuery.")

# Director dimension table
director_table_ref = f"{project_id}.{dataset_id}.dim_director"
client.load_table_from_dataframe(dim_director, director_table_ref, job_config=bigquery.LoadJobConfig(write_disposition="WRITE_TRUNCATE")).result()

# Genre dimension table
genre_table_ref = f"{project_id}.{dataset_id}.dim_genre"
client.load_table_from_dataframe(dim_genre, genre_table_ref, job_config=bigquery.LoadJobConfig(write_disposition="WRITE_TRUNCATE")).result()

print("Dimension tables uploaded to BigQuery successfully.")
