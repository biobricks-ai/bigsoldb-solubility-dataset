import pandas as pd
import sys

try:
    df = pd.read_parquet('brick/data.parquet')
    print(f"Successfully read parquet. Shape: {df.shape}")
    print(df.head())
except Exception as e:
    print(f"Error reading parquet: {e}")
    sys.exit(1)
