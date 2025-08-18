import pandas as pd
import glob

# Load all Parquet parts
files = glob.glob("/home/irti2511/imdb-pipeline/data/processed/movies_with_directors.parquet/*.parquet")
df = pd.concat([pd.read_parquet(f) for f in files])

# Replace "\N" with proper NaN
df.replace("\\N", pd.NA, inplace=True)

# Drop all rows with any missing values
df_cleaned = df.dropna()

# Check missing values after cleaning
print("Missing values per column after cleaning:\n", df_cleaned.isna().sum())

# Save cleaned dataset as Parquet
df_cleaned.to_parquet("/home/irti2511/imdb-pipeline/data/processed/movies_with_directors_cleaned.parquet", index=False)

print("Cleaned dataset saved successfully!")
