"""
Migration script to add video_url column to existing articles database
"""
import sqlite3

def migrate_add_video_url():
    # Connect to the database
    conn = sqlite3.connect('articles.db')
    cursor = conn.cursor()
    
    try:
        # Check if video_url column already exists
        cursor.execute("PRAGMA table_info(articles)")
        columns = [column[1] for column in cursor.fetchall()]
        
        if 'video_url' not in columns:
            # Add video_url column
            cursor.execute("""
                ALTER TABLE articles 
                ADD COLUMN video_url VARCHAR(500)
            """)
            conn.commit()
            print("✅ Successfully added video_url column to articles table")
        else:
            print("ℹ️  video_url column already exists")
            
    except Exception as e:
        print(f"❌ Error during migration: {e}")
        conn.rollback()
    finally:
        conn.close()

if __name__ == "__main__":
    print("Starting database migration...")
    migrate_add_video_url()
    print("Migration completed!")
