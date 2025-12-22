"""
Database configuration module.
Loads database credentials from environment variables or uses defaults.
"""
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Database configuration dictionary
DB_CONFIG = {
    'host': os.getenv('DB_HOST', 'localhost'),
    'port': int(os.getenv('DB_PORT', '3306')),
    'database': os.getenv('DB_NAME', 'mydb'),
    'user': os.getenv('DB_USER', 'root'),
    'password': os.getenv('DB_PASSWORD', 'Vyldram1!'),
    'charset': os.getenv('DB_CHARSET', 'utf8mb4'),
    'collation': os.getenv('DB_COLLATION', 'utf8mb4_general_ci'),
    'autocommit': os.getenv('DB_AUTOCOMMIT', 'False').lower() == 'true',
    'raise_on_warnings': os.getenv('DB_RAISE_ON_WARNINGS', 'True').lower() == 'true'
}
