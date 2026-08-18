from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["urbanladder"]
collection = db["pdp_links"]
pdp_table = collection["pdp_data"]