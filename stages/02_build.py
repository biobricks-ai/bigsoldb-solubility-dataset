import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq
import re
import os

input_path = "download/BigSolDBv2.0.csv"
output_path = "brick/data.parquet"

print(f"Reading {input_path}...")
df = pd.read_csv(input_path)

# Standardize column names
def clean_col(col):
    col = col.strip().lower()
    # Replace special chars with underscore
    col = re.sub(r'[^a-z0-9]+', '_', col)
    return col.strip('_')

df.columns = [clean_col(c) for c in df.columns]

print("Columns found:", df.columns.tolist())

# Ensure output directory exists
os.makedirs(os.path.dirname(output_path), exist_ok=True)

# Save to parquet
print(f"Saving to {output_path}...")
df.to_parquet(output_path, index=False)
print("Build complete.")
