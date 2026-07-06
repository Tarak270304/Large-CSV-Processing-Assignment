# Large CSV Processing Service

A Flask-based CSV Import Service that processes large CSV files (up to 1 million+ records) asynchronously using Celery and Redis. The application accepts CSV uploads, stores upload information in the database, processes employee records in the background, and provides APIs to track upload progress.

---

# Features

* Upload CSV files through REST API
* Asynchronous CSV processing using Celery
* Redis as the message broker
* SQLAlchemy ORM for database operations
* Upload progress tracking
* Batch processing for handling large datasets
* REST APIs to check upload status
* Docker support
* Environment variable configuration using `.env`

---

# Technology Stack

* Python 3.x
* Flask
* Flask-SQLAlchemy
* SQLAlchemy
* Celery
* Redis
* SQLite
* Docker
* Python Dotenv

---

# Project Structure

```
Large-CSV-Processing-Assignment/
│
├── app.py
├── config.py
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── .env
│
├── database/
│   └── database.py
│
├── models/
│   ├── employee.py
│   └── upload.py
│
├── routes/
│   └── upload_routes.py
│
├── workers/
│   └── csv_worker.py
│
├── uploads/
│
├── postman/
│   └── CSV_Import_Service.postman_collection.json
│
└── README.md
```

---

# Database Schema

## uploads

| Column            | Type     |
| ----------------- | -------- |
| id                | Integer  |
| file_name         | String   |
| status            | String   |
| total_records     | Integer  |
| processed_records | Integer  |
| uploaded_at       | DateTime |

---

## employees

| Column      | Type    |
| ----------- | ------- |
| id          | Integer |
| employee_id | String  |
| name        | String  |
| email       | String  |
| department  | String  |
| salary      | Decimal |
| upload_id   | Integer |

---

# Installation

Clone the repository

```bash
git clone <repository-url>
cd Large-CSV-Processing-Assignment
```

Create a virtual environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# Environment Variables

Create a `.env` file in the project root.

Example:

```env
SECRET_KEY=your_secret_key
SQLALCHEMY_DATABASE_URI=sqlite:///employees.db
REDIS_URL=redis://localhost:6379/0
UPLOAD_FOLDER=uploads
```

---

# Database Setup

Create the database tables.

```bash
python app.py
```

The application automatically creates the required database tables if they do not already exist.

---

# Redis Setup

Install Redis and start the server.

Windows (using Docker)

```bash
docker run -d -p 6379:6379 redis
```

Linux/macOS

```bash
redis-server
```

Verify Redis is running

```bash
redis-cli ping
```

Expected output

```
PONG
```

---

# Running the Flask Application

```bash
python app.py
```

Server starts at

```
http://127.0.0.1:5000
```

---

# Running the Celery Worker

Open another terminal.

```bash
celery -A workers.csv_worker.celery_app worker --loglevel=info
```

The worker listens for uploaded CSV files and processes them in the background.

---

# Docker Setup

Build the Docker image

```bash
docker build -t csv-import-service .
```

Run the container

```bash
docker run -p 5000:5000 csv-import-service
```

If Docker Compose is available

```bash
docker-compose up --build
```

---

# API Endpoints

## Upload CSV

**POST**

```
/uploads
```

Content-Type

```
multipart/form-data
```

Body

```
file : employees_1000000.csv
```

Response

```json
{
  "upload_id": 1,
  "status": "PENDING"
}
```

---

## Get Upload Status

**GET**

```
/uploads/<upload_id>
```

Example

```
GET /uploads/1
```

Sample Response

```json
{
  "upload_id": 1,
  "status": "PROCESSING",
  "total_records": 1000000,
  "processed_records": 452321
}
```

---

## List All Uploads

**GET**

```
/uploads
```

Sample Response

```json
[
  {
    "id":1,
    "file_name":"employees.csv",
    "status":"COMPLETED",
    "processed_records":1000000
  }
]
```

---

# Testing Using Postman

1. Start Redis.
2. Start the Flask application.
3. Start the Celery worker.
4. Open the provided Postman collection.
5. Upload a CSV file using the Upload API.
6. Use the Status API to monitor progress.
7. Verify employee records are inserted into the database.

---

# Sample CSV Format

```
employee_id,name,email,department,salary,upload_id
EMP000001,John Smith,john@example.com,Engineering,55000.00,1
EMP000002,Alice Brown,alice@example.com,HR,48000.00,1
```

---

# Error Handling

The application handles:

* Invalid file uploads
* Empty CSV files
* Missing required columns
* Database insertion errors
* Background task failures

---




