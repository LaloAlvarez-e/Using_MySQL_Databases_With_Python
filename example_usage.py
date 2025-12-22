"""
Example script demonstrating how to use the Database class.
Make sure to configure your .env file before running this script.
"""
import sys
import os

# Add app directory to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'app'))

from database import Database
from logger import logger


def main():
    """Main function to demonstrate database operations."""
    logger.info("Starting database example...")
    
    # Create database instance - set create_db_if_missing=True to auto-create database
    db = Database(create_db_if_missing=True)
    
    # Get connection from pool
    connection = db.get_connection()
    
    if connection:
        try:
            # Create cursor
            cursor = connection.cursor()
            
            # Example query - Get MySQL version
            cursor.execute("SELECT VERSION()")
            version = cursor.fetchone()
            logger.info(f"MySQL Version: {version[0]}")
            
            # Example query - Show current database
            cursor.execute("SELECT DATABASE()")
            current_db = cursor.fetchone()
            logger.info(f"Current Database: {current_db[0]}")
            
            # Example query - Show tables
            cursor.execute("SHOW TABLES")
            tables = cursor.fetchall()
            
            if tables:
                logger.info("Tables in database:")
                for table in tables:
                    logger.info(f"  - {table[0]}")
            else:
                logger.info("No tables found in database")
            
            # Close cursor
            cursor.close()
            
        except Exception as e:
            logger.error(f"Error executing queries: {e}")
        
        finally:
            # Return connection to pool
            db.close_connection(connection)
    
    logger.info("Database example completed.")


if __name__ == "__main__":
    main()
