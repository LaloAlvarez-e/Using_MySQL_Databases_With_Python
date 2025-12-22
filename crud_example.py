"""
Advanced example demonstrating CRUD operations with MySQL.
Creates a sample users table and performs various database operations.
"""
import sys
import os

# Add app directory to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'app'))

from database import Database
from logger import logger


def create_users_table(db: Database):
    """Create a sample users table."""
    connection = db.get_connection()
    if not connection:
        return False
    
    try:
        cursor = connection.cursor()
        
        # Create users table
        create_table_query = """
        CREATE TABLE IF NOT EXISTS users (
            id INT AUTO_INCREMENT PRIMARY KEY,
            username VARCHAR(50) NOT NULL UNIQUE,
            email VARCHAR(100) NOT NULL UNIQUE,
            full_name VARCHAR(100),
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
        )
        """
        cursor.execute(create_table_query)
        logger.info("Users table created successfully.")
        
        cursor.close()
        connection.commit()
        return True
        
    except Exception as e:
        logger.error(f"Error creating table: {e}")
        connection.rollback()
        return False
    
    finally:
        db.close_connection(connection)


def insert_user(db: Database, username: str, email: str, full_name: str):
    """Insert a new user into the database."""
    connection = db.get_connection()
    if not connection:
        return False
    
    try:
        cursor = connection.cursor()
        
        insert_query = """
        INSERT INTO users (username, email, full_name)
        VALUES (%s, %s, %s)
        """
        cursor.execute(insert_query, (username, email, full_name))
        connection.commit()
        
        user_id = cursor.lastrowid
        logger.info(f"User inserted successfully with ID: {user_id}")
        
        cursor.close()
        return True
        
    except Exception as e:
        logger.error(f"Error inserting user: {e}")
        connection.rollback()
        return False
    
    finally:
        db.close_connection(connection)


def get_all_users(db: Database):
    """Retrieve all users from the database."""
    connection = db.get_connection()
    if not connection:
        return []
    
    try:
        cursor = connection.cursor(dictionary=True)
        
        cursor.execute("SELECT * FROM users ORDER BY id")
        users = cursor.fetchall()
        
        logger.info(f"Retrieved {len(users)} users from database.")
        cursor.close()
        return users
        
    except Exception as e:
        logger.error(f"Error retrieving users: {e}")
        return []
    
    finally:
        db.close_connection(connection)


def update_user(db: Database, user_id: int, full_name: str):
    """Update a user's full name."""
    connection = db.get_connection()
    if not connection:
        return False
    
    try:
        cursor = connection.cursor()
        
        update_query = "UPDATE users SET full_name = %s WHERE id = %s"
        cursor.execute(update_query, (full_name, user_id))
        connection.commit()
        
        rows_affected = cursor.rowcount
        logger.info(f"Updated {rows_affected} user(s).")
        
        cursor.close()
        return rows_affected > 0
        
    except Exception as e:
        logger.error(f"Error updating user: {e}")
        connection.rollback()
        return False
    
    finally:
        db.close_connection(connection)


def delete_user(db: Database, user_id: int):
    """Delete a user by ID."""
    connection = db.get_connection()
    if not connection:
        return False
    
    try:
        cursor = connection.cursor()
        
        delete_query = "DELETE FROM users WHERE id = %s"
        cursor.execute(delete_query, (user_id,))
        connection.commit()
        
        rows_affected = cursor.rowcount
        logger.info(f"Deleted {rows_affected} user(s).")
        
        cursor.close()
        return rows_affected > 0
        
    except Exception as e:
        logger.error(f"Error deleting user: {e}")
        connection.rollback()
        return False
    
    finally:
        db.close_connection(connection)


def main():
    """Main function demonstrating CRUD operations."""
    logger.info("=" * 60)
    logger.info("Starting MySQL CRUD operations example...")
    logger.info("=" * 60)
    
    # Initialize database
    db = Database(create_db_if_missing=True)
    
    # Create table
    logger.info("\n[1] Creating users table...")
    create_users_table(db)
    
    # Insert users
    logger.info("\n[2] Inserting sample users...")
    insert_user(db, "john_doe", "john@example.com", "John Doe")
    insert_user(db, "jane_smith", "jane@example.com", "Jane Smith")
    insert_user(db, "bob_wilson", "bob@example.com", "Bob Wilson")
    
    # Read all users
    logger.info("\n[3] Retrieving all users...")
    users = get_all_users(db)
    for user in users:
        logger.info(f"  User: {user['username']} | Email: {user['email']} | Name: {user['full_name']}")
    
    # Update a user
    logger.info("\n[4] Updating user with ID 1...")
    update_user(db, 1, "John Updated Doe")
    
    # Read again to see changes
    logger.info("\n[5] Retrieving users after update...")
    users = get_all_users(db)
    for user in users:
        logger.info(f"  User: {user['username']} | Email: {user['email']} | Name: {user['full_name']}")
    
    # Delete a user
    logger.info("\n[6] Deleting user with ID 2...")
    delete_user(db, 2)
    
    # Final read
    logger.info("\n[7] Final user list...")
    users = get_all_users(db)
    for user in users:
        logger.info(f"  User: {user['username']} | Email: {user['email']} | Name: {user['full_name']}")
    
    logger.info("\n" + "=" * 60)
    logger.info("CRUD operations example completed successfully!")
    logger.info("=" * 60)


if __name__ == "__main__":
    main()
