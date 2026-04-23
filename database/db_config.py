import sqlite3
import os
from contextlib import contextmanager

DATABASE_PATH = os.path.join(os.path.dirname(__file__), 'sqlite.db')

class DatabaseConfig:
    @staticmethod
    def get_connection():
        """Get database connection"""
        conn = sqlite3.connect(DATABASE_PATH)
        conn.row_factory = sqlite3.Row
        return conn
    
    @staticmethod
    @contextmanager
    def get_cursor():
        """Context manager for database cursor"""
        conn = DatabaseConfig.get_connection()
        cursor = conn.cursor()
        try:
            yield cursor
            conn.commit()
        except Exception as e:
            conn.rollback()
            raise e
        finally:
            cursor.close()
            conn.close()
    
    @staticmethod
    def execute_query(query, params=None):
        """Execute a query and return results"""
        with DatabaseConfig.get_cursor() as cursor:
            if params:
                cursor.execute(query, params)
            else:
                cursor.execute(query)
            return cursor.fetchall()
    
    @staticmethod
    def execute_insert(query, params=None):
        """Execute insert query and return last row id"""
        with DatabaseConfig.get_cursor() as cursor:
            if params:
                cursor.execute(query, params)
            else:
                cursor.execute(query)
            return cursor.lastrowid
    
    @staticmethod
    def execute_update(query, params=None):
        """Execute update query and return number of affected rows"""
        with DatabaseConfig.get_cursor() as cursor:
            if params:
                cursor.execute(query, params)
            else:
                cursor.execute(query)
            return cursor.rowcount
    
    @staticmethod
    def init_database():
        """Initialize database with schema"""
        init_sql_path = os.path.join(os.path.dirname(__file__), 'init.sql')
        with open(init_sql_path, 'r') as f:
            sql_script = f.read()
        
        with DatabaseConfig.get_cursor() as cursor:
            cursor.executescript(sql_script)
        
        print("Database initialized successfully!")