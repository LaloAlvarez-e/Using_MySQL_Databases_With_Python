# Quick Reference Guide

## Project Overview
This project provides a robust MySQL database connection framework with connection pooling, logging, and error handling.

## Files Created

### Core Modules (`app/` directory)
- **`config.py`** - Database configuration from environment variables
- **`logger.py`** - Centralized logging (console + file)
- **`utils.py`** - Utility functions (error handling)
- **`database.py`** - Database class with connection pooling

### Example Scripts
- **`example_usage.py`** - Basic connection and query examples
- **`crud_example.py`** - Complete CRUD operations demonstration

### Configuration
- **`.env.example`** - Template for environment variables
- **`requirements.txt`** - Python dependencies

## Quick Start

### 1. Activate Virtual Environment
```powershell
# Using bypass for execution policy
powershell -ExecutionPolicy Bypass -File .\activate_env.ps1

# Or directly
venv\Scripts\python.exe your_script.py
```

### 2. Configure Database
Copy `.env.example` to `.env` and update with your credentials:
```bash
DB_HOST=localhost
DB_PORT=3306
DB_NAME=mydb
DB_USER=root
DB_PASSWORD=your_password
```

### 3. Run Examples
```powershell
# Basic example
venv\Scripts\python.exe .\example_usage.py

# CRUD operations
venv\Scripts\python.exe .\crud_example.py
```

## Usage Examples

### Basic Connection
```python
from database import Database

# Create database instance (auto-creates DB if missing)
db = Database(create_db_if_missing=True)

# Get connection from pool
connection = db.get_connection()

if connection:
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM users")
    results = cursor.fetchall()
    
    cursor.close()
    db.close_connection(connection)
```

### Insert Data
```python
connection = db.get_connection()
cursor = connection.cursor()

query = "INSERT INTO users (username, email) VALUES (%s, %s)"
cursor.execute(query, ("john_doe", "john@example.com"))
connection.commit()

cursor.close()
db.close_connection(connection)
```

### Query with Dictionary Results
```python
connection = db.get_connection()
cursor = connection.cursor(dictionary=True)

cursor.execute("SELECT * FROM users")
users = cursor.fetchall()

for user in users:
    print(f"Username: {user['username']}, Email: {user['email']}")

cursor.close()
db.close_connection(connection)
```

## Features

### ✅ Connection Pooling
- Reuses connections for better performance
- Configurable pool size (default: 5)
- Automatic connection management

### ✅ Logging
- Console and file logging
- Daily log rotation
- Detailed error information
- Logs saved to `logs/` directory

### ✅ Error Handling
- Centralized error handling
- Detailed error logging with codes
- Graceful degradation

### ✅ Auto-Database Creation
- Automatically creates database if it doesn't exist
- Optional feature (set `create_db_if_missing=True`)

## Database Class Methods

```python
class Database:
    def __init__(self, create_db_if_missing=False)
        # Initialize connection pool
    
    def get_connection(self) -> Optional[MySQLConnection]
        # Get connection from pool
    
    def close_connection(self, connection: MySQLConnection)
        # Return connection to pool
```

## Troubleshooting

### Database doesn't exist
- Use `Database(create_db_if_missing=True)` to auto-create
- Or manually create: `CREATE DATABASE mydb;`

### Connection errors
- Check MySQL server is running
- Verify credentials in `.env` file
- Check firewall settings

### Import errors
- Ensure virtual environment is activated
- Install requirements: `venv\Scripts\python.exe -m pip install -r requirements.txt`

## Log Files
Logs are saved to: `logs/app_YYYYMMDD.log`

Example log entry:
```
2025-12-17 01:47:34 - mysql_app - INFO - User inserted successfully with ID: 1
```

## Next Steps
- Add more complex queries
- Implement transactions
- Add data validation
- Create ORM models with SQLAlchemy
- Add unit tests
