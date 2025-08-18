import pandas as pd
import glob

# Load all Parquet files
files = glob.glob("/home/irti2511/imdb-pipeline/data/processed/movies_with_directors.parquet/*.parquet")
df = pd.concat([pd.read_parquet(f) for f in files])

# Quick checks
print("First 5 rows:")
print(df.head(), "\n")

print("Column info:")
print(df.info(), "\n")

print("Summary statistics:")
print(df.describe(), "\n")

print("Missing values per column:")
print(df.isna().sum(), "\n")

print("Duplicate rows count:")
print(df.duplicated().sum(), "\n")
