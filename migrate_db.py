#!/usr/bin/env python3
"""
Database migration script to add image_url column to existing articles table
"""

import sqlite3
import os

def migrate_database():
    """Add image_url column to articles table if it doesn't exist"""
    db_path = "articles.db"
    
    if not os.path.exists(db_path):
        print("Database doesn't exist yet. It will be created when the app starts.")
        return
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    try:
        # Check if image_url column exists
        cursor.execute("PRAGMA table_info(articles)")
        columns = [column[1] for column in cursor.fetchall()]
        
        if 'image_url' not in columns:
            print("Adding image_url column to articles table...")
            cursor.execute("ALTER TABLE articles ADD COLUMN image_url TEXT")
            conn.commit()
            print("✅ Successfully added image_url column!")
        else:
            print("✅ image_url column already exists!")
            
    except sqlite3.Error as e:
        print(f"❌ Error during migration: {e}")
    finally:
        conn.close()

if __name__ == "__main__":
    migrate_database()
