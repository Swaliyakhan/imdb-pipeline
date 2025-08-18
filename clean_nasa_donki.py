import pandas as pd

# Load raw DONKI data
df = pd.read_json("donki_data.json")

# Select relevant columns
df = df[[
    "flrID", "catalog", "instruments", "beginTime", "peakTime",
    "endTime", "classType", "sourceLocation", "activeRegionNum",
    "note", "submissionTime", "link"
]]

# Optionally, flatten the instruments column (list of dicts)
df["instrumentNames"] = df["instruments"].apply(lambda x: ", ".join([i["displayName"] for i in x]) if isinstance(x, list) else "")

# Drop original instruments column
df = df.drop(columns=["instruments"])

# Save as Parquet
df.to_parquet("nasa_donki_cleaned.parquet", index=False)

# Check missing values
print("Missing values per column after cleaning:")
print(df.isna().sum())
print("Cleaned dataset saved successfully!")

