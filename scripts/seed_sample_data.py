#!/usr/bin/env python3
import sys
import os
from datetime import datetime

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from database.db_config import DatabaseConfig

def seed_data():
    print("Seeding sample data...")
    
    # Insert sample user
    DatabaseConfig.execute_insert("""
        INSERT OR IGNORE INTO users (id, username, email, password_hash)
        VALUES (1, 'demo_user', 'demo@example.com', 'demo_hash_123')
    """)
    
    # Insert sample code file
    DatabaseConfig.execute_insert("""
        INSERT OR IGNORE INTO code_files (id, user_id, filename, original_code, language, file_size)
        VALUES (1, 1, 'sample_calculator.py', 
        'def add(a,b):\n    return a+b\n\ndef subtract(a,b):\n    return a-b', 
        'python', 68)
    """)
    
    print("✓ Sample data seeded successfully!")

if __name__ == "__main__":
    seed_data()