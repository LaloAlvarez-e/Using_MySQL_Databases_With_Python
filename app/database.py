import mysql.connector
from mysql.connector import Error
from mysql.connector import pooling
from config import DB_CONFIG
from logger import logger
from utils import handle_db_error
from typing import Optional



class Database:
    def __init__(self, create_db_if_missing=False):
        """
        Initialize database connection pool.
        
        Args:
            create_db_if_missing: If True, will attempt to create the database if it doesn't exist
        """
        self.connection_pool = None
        try:
            self.connection_pool = pooling.MySQLConnectionPool(
                pool_name="mypool",
                pool_size=5,
                **DB_CONFIG
            )
            logger.info("Database connection pool created successfully.")
        except Error as e:
            if e.errno == 1049 and create_db_if_missing:  # Unknown database error
                logger.warning(f"Database '{DB_CONFIG['database']}' does not exist. Attempting to create it...")
                if self._create_database():
                    # Try again after creating database
                    try:
                        self.connection_pool = pooling.MySQLConnectionPool(
                            pool_name="mypool",
                            pool_size=5,
                            **DB_CONFIG
                        )
                        logger.info("Database connection pool created successfully after creating database.")
                    except Error as e2:
                        handle_db_error(e2)
                        raise
                else:
                    handle_db_error(e)
                    raise
            else:
                handle_db_error(e)
                raise

    def _create_database(self) -> bool:
        """
        Create the database if it doesn't exist.
        
        Returns:
            True if database was created successfully, False otherwise
        """
        try:
            # Connect without specifying database
            config_without_db = {k: v for k, v in DB_CONFIG.items() if k != 'database'}
            connection = mysql.connector.connect(**config_without_db)
            cursor = connection.cursor()
            
            # Create database
            db_name = DB_CONFIG['database']
            cursor.execute(f"CREATE DATABASE IF NOT EXISTS `{db_name}` CHARACTER SET {DB_CONFIG['charset']} COLLATE {DB_CONFIG['collation']}")
            logger.info(f"Database '{db_name}' created successfully.")
            
            cursor.close()
            connection.close()
            return True
            
        except Error as e:
            logger.error(f"Failed to create database: {e}")
            return False
    
    def get_connection(self) -> Optional[mysql.connector.MySQLConnection]:
        if not self.connection_pool:
            logger.error("Connection pool is not initialized. Cannot get connection.")
            return None
            
        try:
            connection = self.connection_pool.get_connection()
            if connection.is_connected():
                logger.info("Successfully retrieved connection from pool.")
                return connection
        except Error as e:
            handle_db_error(e)
        return None

    def close_connection(self, connection: mysql.connector.MySQLConnection):
        try:
            if connection.is_connected():
                connection.close()
                logger.info("Connection returned to pool.")
        except Error as e:
            handle_db_error(e)