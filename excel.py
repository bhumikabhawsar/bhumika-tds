from pymongo import MongoClient
import pandas as pd

client = MongoClient("mongodb://localhost:27017/")

db = client["urbanladder"]

# Product data collection
pdp_table = db["pdp_links.pdp_data"]

data = list(pdp_table.find({}))

print("Number of products found:", len(data))

df = pd.DataFrame(data)

df.drop(columns=["_id"], inplace=True, errors="ignore")

df.to_excel("urbanladder_products.xlsx", index=False)

print(f"Exported {len(df)} products to Excel successfully!")

client.close()