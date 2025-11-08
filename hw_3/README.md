# Industrial Automation Homework 3

This project demonstrates a simple industrial automation data pipeline using Docker, MongoDB, Python, and a REST API server.

## Solution Overview

The solution consists of three main services, orchestrated using Docker Compose:

1. **MongoDB Container**  
   Runs a MongoDB instance on a custom port (`27018`) inside a Docker network.

2. **Python Script Container**  
   Reads data from a CSV file and inserts it into the MongoDB database (`industrial_automation`).  
   The script connects to the MongoDB container using environment variables.

3. **REST Server Container**  
   Provides a Flask-based HTTP REST API to retrieve records from MongoDB.  
   Main endpoints:
   - `GET /records` — Returns records from MongoDB (supports `limit` and `collection` query parameters)
   - `GET /health` — Health check endpoint
   - `GET /` — API documentation

## How to Run

1. **Navigate to the project directory:**
   ```bash
   cd hw_3
   ```

2. **Build and start all services:**
   ```bash
   docker-compose up --build
   ```
   Or run in detached mode:
   ```bash
   docker-compose up --build -d
   ```

3. **Access the REST API:**
   - [http://localhost:5000/records](http://localhost:5000/records) — Retrieve records
   - [http://localhost:5000/health](http://localhost:5000/health) — Health check

## Example API Usage

- Get all records:
  ```bash
  curl http://localhost:5000/records
  ```
- Get first 10 records:
  ```bash
  curl "http://localhost:5000/records?limit=10"
  ```
- Get records from a specific collection:
  ```bash
  curl "http://localhost:5000/records?collection=data_collection&limit=5"
  ```

## Project Structure

```
hw_3/
├── docker-compose.yml
├── python_script/
│   └── ... (Python script and Dockerfile)
├── rest_server/
│   └── src/
│       └── app.py
└── README.md
```

## Notes

- All services communicate over a custom Docker network (`hw3_network`).
- Environment variables are used for configuration and connection details.
- The REST server uses a custom JSON encoder to handle MongoDB ObjectId serialization.
