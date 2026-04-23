#!/usr/bin/env python3
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from database.db_config import DatabaseConfig

def main():
    print("Setting up database...")
    try:
        DatabaseConfig.init_database()
        print("✓ Database setup completed successfully!")
    except Exception as e:
        print(f"✗ Database setup failed: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()