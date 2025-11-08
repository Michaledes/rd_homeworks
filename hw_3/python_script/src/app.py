# Read data.csv
# Put it into MongoDB
import os
import logging

import pandas as pd
from pymongo import MongoClient
from pymongo.database import Database, Collection
from pymongo.errors import ServerSelectionTimeoutError

logging.basicConfig(level=logging.INFO)

MONGO_HOST = os.getenv("MONGO_HOST", "localhost")
MONGO_DB = os.getenv("MONGO_DB", "industrial_automation")
MONGO_PORT= os.getenv("MONGO_PORT", "27018")


def read_csv(file_path):
    df = pd.read_csv(file_path)
    logging.info(f"Read {len(df)} records from {file_path}")
    return df

def connect_to_mongodb():
    try:
        client = MongoClient(
            f"mongodb://{MONGO_HOST}:{MONGO_PORT}/", serverSelectionTimeoutMS=5000
        )
        client.server_info()
        logging.info("MongoDB connection successful")

        db: Database = client[MONGO_DB]
        logging.info(f"Connected to MongoDB at {MONGO_HOST}:{MONGO_PORT}")

        return client, db
    
    except Exception as e:
        logging.error(f"Error connecting to MongoDB: {e}")
        return None, None

def insert_into_mongo(df, collection_name):
    client, db = connect_to_mongodb()
    if db is None:
        logging.error("Database connection failed. Cannot insert data.")
        return

    collection = db[collection_name]
    records = df.to_dict(orient="records")
    try:
        collection.insert_many(records)
        logging.info(f"Inserted {len(records)} records into collection '{collection_name}'")
    except Exception as e:
        logging.error(f"Error inserting records into MongoDB: {e}")

def read_from_mongo(collection_name):
    client, db = connect_to_mongodb()
    if db is None:
        logging.error("Database connection failed. Cannot read data.")
        return []

    collection: Collection = db[collection_name]
    try:
        records = list(collection.find())
        logging.info(f"Read {len(records)} records from collection '{collection_name}'")
        return records
    except Exception as e:
        logging.error(f"Error reading records from MongoDB: {e}")
        return []

if __name__ == "__main__":
    file_path = "data.csv"
    collection_name = "data_collection"

    logging.info(f"database... {MONGO_DB}")
    logging.info(f"host... {MONGO_HOST}")
    logging.info(f"port... {MONGO_PORT}")
    
    df = read_csv(file_path)
    insert_into_mongo(df, collection_name)
    records = read_from_mongo(collection_name)
    for record in records[:5]:  # Print first 5 records
        logging.info(record)

    logging.info("Script completed.")
