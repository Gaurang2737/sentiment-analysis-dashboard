import pandas as pd
import time

print("Starting data producer...")

try:
    df = pd.read_csv('Reviews.csv', engine='python')
except FileNotFoundError:
    print("Error: Reviews.csv not found. Please make sure the dataset is in the same folder.")
    exit()

STREAM_FILE = "live_stream.csv"

for i, row in df.iterrows():
    review_data = pd.DataFrame([row])

    review_data.to_csv(STREAM_FILE, index=False)
    print(f"Sent review #{i}: ProductId - {row['ProductId']}")
    time.sleep(3)

print("Data producer finished.")