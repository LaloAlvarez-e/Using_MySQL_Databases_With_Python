"""
Utility functions for database operations.
"""
from mysql.connector import Error
from logger import logger


def handle_db_error(error: Error, custom_message: str = None):
    """
    Handle database errors with proper logging.
    
    Args:
        error: MySQL Error object
        custom_message: Optional custom error message
    """
    error_message = custom_message or "Database error occurred"
    logger.error(f"{error_message}: {error}")
    
    # Log specific error details
    if hasattr(error, 'errno'):
        logger.error(f"Error Code: {error.errno}")
    if hasattr(error, 'sqlstate'):
        logger.error(f"SQL State: {error.sqlstate}")
    if hasattr(error, 'msg'):
        logger.error(f"Message: {error.msg}")
