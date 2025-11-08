# Run REST server
# Read from MongoDB and print some records
import logging
import os
import json
from flask import Flask, jsonify, request
from pymongo import MongoClient
from pymongo.database import Database, Collection
from pymongo.errors import ServerSelectionTimeoutError
from bson import ObjectId

MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27018/")
MONGO_DB = os.getenv("MONGO_DB", "industrial_automation")

logging.basicConfig(level=logging.INFO)

# Create Flask app
app = Flask(__name__)

class JSONEncoder(json.JSONEncoder):
    """Custom JSON encoder to handle MongoDB ObjectId"""
    def default(self, obj):
        if isinstance(obj, ObjectId):
            return str(obj)
        return super().default(obj)

app.json_encoder = JSONEncoder

def connect_to_mongodb():
    try:
        client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=5000)
        client.server_info()
        logging.info("MongoDB connection successful")

        db: Database = client[MONGO_DB]
        logging.info(f"Connected to MongoDB at {MONGO_URI}")

        return client, db
    
    except Exception as e:
        logging.error(f"Error connecting to MongoDB: {e}")
        return None, None
    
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
    
@app.route('/records', methods=['GET'])
def get_records():
    """GET endpoint to retrieve records from MongoDB"""
    try:
        # Get query parameters
        limit = request.args.get('limit', type=int)
        collection_name = request.args.get('collection', default='data_collection')
        
        # Read records from MongoDB
        records = read_from_mongo(collection_name, limit)
        
        if not records:
            return jsonify({
                'status': 'success',
                'message': 'No records found',
                'data': [],
                'count': 0
            }), 200
        
        return jsonify({
            'status': 'success',
            'message': f'Retrieved {len(records)} records',
            'data': records,
            'count': len(records)
        }), 200
        
    except Exception as e:
        logging.error(f"Error in get_records endpoint: {e}")
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 500

@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'message': 'REST server is running'
    }), 200

@app.route('/', methods=['GET'])
def home():
    """Home endpoint with API documentation"""
    return jsonify({
        'message': 'Industrial Automation REST API',
        'endpoints': {
            '/records': 'GET - Retrieve records from MongoDB',
            '/health': 'GET - Health check',
        },
        'parameters': {
            'limit': 'Number of records to return (optional)',
            'collection': 'Collection name (default: data_collection)'
        }
    }), 200
    
if __name__ == "__main__":
    collection_name = "data_collection"
    
    records = read_from_mongo(collection_name)
    for record in records[:5]:  # Print first 5 records
        logging.info(record)

    logging.info("Starting REST server...")
    
     # Test connection on startup
    client, db = connect_to_mongodb()
    if db is not None:
        logging.info("Starting Flask REST server...")
        app.run(host='0.0.0.0', port=5000, debug=True)
    else:
        logging.error("Cannot start server - MongoDB connection failed")