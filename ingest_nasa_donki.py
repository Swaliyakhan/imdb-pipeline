import requests
from google.cloud import storage
import json

# ----- Project Configuration -----
GCP_PROJECT = "imdb-nasa-pipeline"
GCS_RAW_BUCKET = "imdb-nasa-pipeline-nasa-raw"
NASA_API_KEY = "6kTqKVwxfGigTAufbTNeJ5EF0NWBX25fSGey5pCq"

# ----- NASA DONKI API -----
DONKI_URL = f"https://api.nasa.gov/DONKI/FLR?api_key={NASA_API_KEY}"

# Fetch data from NASA
response = requests.get(DONKI_URL)
response.raise_for_status()
data = response.json()

# Save locally
local_file = "donki_data.json"
with open(local_file, "w") as f:
    json.dump(data, f, indent=2)

# Upload to GCS
client = storage.Client(project=GCP_PROJECT)
bucket = client.bucket(GCS_RAW_BUCKET)
blob = bucket.blob(local_file)
blob.upload_from_filename(local_file)

print(f"Data uploaded to gs://{GCS_RAW_BUCKET}/{local_file}")

