import mysql.connector
from mysql.connector import Error
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def create_database():
    """Create the Moodify database and tables"""
    try:
        # Connect to MySQL server
        connection = mysql.connector.connect(
            host=os.getenv('DB_HOST', 'localhost'),
            user=os.getenv('DB_USER', 'root'),
            password=os.getenv('DB_PASSWORD', ''),
            port=os.getenv('DB_PORT', 3306)
        )
        
        if connection.is_connected():
            cursor = connection.cursor()
            
            # Create database
            cursor.execute("CREATE DATABASE IF NOT EXISTS moodify")
            print("Database 'moodify' created successfully or already exists")
            
            # Use the database
            cursor.execute("USE moodify")
            
            # Create users table
            create_users_table = """
            CREATE TABLE IF NOT EXISTS users (
                user_id INT AUTO_INCREMENT PRIMARY KEY,
                username VARCHAR(50) UNIQUE NOT NULL
            )
            """
            cursor.execute(create_users_table)
            print("Users table created successfully")
            
            # Create songs table
            create_songs_table = """
            CREATE TABLE IF NOT EXISTS songs (
                song_id INT AUTO_INCREMENT PRIMARY KEY,
                title VARCHAR(100) NOT NULL,
                artist VARCHAR(100) NOT NULL,
                UNIQUE KEY unique_song (title, artist)
            )
            """
            cursor.execute(create_songs_table)
            print("Songs table created successfully")
            
            # Create mood_logs table
            create_mood_logs_table = """
            CREATE TABLE IF NOT EXISTS mood_logs (
                log_id INT AUTO_INCREMENT PRIMARY KEY,
                user_id INT,
                song_id INT,
                mood VARCHAR(50) NOT NULL,
                notes TEXT,
                log_date DATE NOT NULL,
                FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE,
                FOREIGN KEY (song_id) REFERENCES songs(song_id) ON DELETE CASCADE
            )
            """
            cursor.execute(create_mood_logs_table)
            print("Mood logs table created successfully")
            
            # Insert a default user if none exists
            cursor.execute("SELECT COUNT(*) FROM users")
            if cursor.fetchone()[0] == 0:
                cursor.execute("INSERT INTO users (username) VALUES ('default_user')")
                print("Default user 'default_user' created")
            
            connection.commit()
            print("Database setup completed successfully!")
            
    except Error as e:
        print(f"Error: {e}")
    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()
            print("Database connection closed")

if __name__ == "__main__":
    create_database()
