import mysql.connector
from mysql.connector import Error
from config import DB_CONFIG
from datetime import date

class MoodifyDB:
    def __init__(self):
        self.config = DB_CONFIG
    
    def get_connection(self):
        """Get database connection"""
        try:
            connection = mysql.connector.connect(**self.config)
            return connection
        except Error as e:
            print(f"Error connecting to database: {e}")
            return None
    
    def add_user(self, username):
        """Add a new user"""
        connection = self.get_connection()
        if not connection:
            return False
        
        try:
            cursor = connection.cursor()
            cursor.execute("INSERT INTO users (username) VALUES (%s)", (username,))
            connection.commit()
            print(f"User '{username}' added successfully!")
            return True
        except Error as e:
            print(f"Error adding user: {e}")
            return False
        finally:
            cursor.close()
            connection.close()
    
    def get_user_id(self, username):
        """Get user ID by username"""
        connection = self.get_connection()
        if not connection:
            return None
        
        try:
            cursor = connection.cursor()
            cursor.execute("SELECT user_id FROM users WHERE username = %s", (username,))
            result = cursor.fetchone()
            return result[0] if result else None
        except Error as e:
            print(f"Error getting user ID: {e}")
            return None
        finally:
            cursor.close()
            connection.close()
    
    def add_song(self, title, artist):
        """Add a song if it doesn't exist, return song_id"""
        connection = self.get_connection()
        if not connection:
            return None
        
        try:
            cursor = connection.cursor()
            
            # Check if song already exists
            cursor.execute("SELECT song_id FROM songs WHERE title = %s AND artist = %s", (title, artist))
            existing_song = cursor.fetchone()
            
            if existing_song:
                return existing_song[0]
            else:
                # Insert new song
                cursor.execute("INSERT INTO songs (title, artist) VALUES (%s, %s)", (title, artist))
                connection.commit()
                song_id = cursor.lastrowid
                print(f"Song '{title}' by {artist} added successfully!")
                return song_id
                
        except Error as e:
            print(f"Error adding song: {e}")
            return None
        finally:
            cursor.close()
            connection.close()
    
    def add_mood_log(self, username, song_title, artist, mood, notes="", log_date=None):
        """Add a mood log entry"""
        if log_date is None:
            log_date = date.today()
        
        # Get user ID
        user_id = self.get_user_id(username)
        if not user_id:
            print(f"User '{username}' not found!")
            return False
        
        # Get or create song
        song_id = self.add_song(song_title, artist)
        if not song_id:
            return False
        
        # Add mood log
        connection = self.get_connection()
        if not connection:
            return False
        
        try:
            cursor = connection.cursor()
            cursor.execute(
                "INSERT INTO mood_logs (user_id, song_id, mood, notes, log_date) VALUES (%s, %s, %s, %s, %s)",
                (user_id, song_id, mood, notes, log_date)
            )
            connection.commit()
            print(f"Mood log added successfully for {username}!")
            return True
        except Error as e:
            print(f"Error adding mood log: {e}")
            return False
        finally:
            cursor.close()
            connection.close()
    
    def get_mood_summary(self, username):
        """Get mood frequency summary for a user"""
        user_id = self.get_user_id(username)
        if not user_id:
            print(f"User '{username}' not found!")
            return []
        
        connection = self.get_connection()
        if not connection:
            return []
        
        try:
            cursor = connection.cursor()
            cursor.execute("""
                SELECT mood, COUNT(*) as count 
                FROM mood_logs 
                WHERE user_id = %s 
                GROUP BY mood 
                ORDER BY count DESC
            """, (user_id,))
            
            results = cursor.fetchall()
            return results
        except Error as e:
            print(f"Error getting mood summary: {e}")
            return []
        finally:
            cursor.close()
            connection.close()
    
    def get_top_songs_by_mood(self, username, mood):
        """Get top songs associated with a specific mood"""
        user_id = self.get_user_id(username)
        if not user_id:
            print(f"User '{username}' not found!")
            return []
        
        connection = self.get_connection()
        if not connection:
            return []
        
        try:
            cursor = connection.cursor()
            cursor.execute("""
                SELECT s.title, s.artist, COUNT(*) as count
                FROM mood_logs ml
                JOIN songs s ON ml.song_id = s.song_id
                WHERE ml.user_id = %s AND ml.mood = %s
                GROUP BY s.song_id
                ORDER BY count DESC
                LIMIT 10
            """, (user_id, mood))
            
            results = cursor.fetchall()
            return results
        except Error as e:
            print(f"Error getting top songs: {e}")
            return []
        finally:
            cursor.close()
            connection.close()
    
    def get_mood_logs(self, username, limit=20):
        """Get recent mood logs for a user"""
        user_id = self.get_user_id(username)
        if not user_id:
            print(f"User '{username}' not found!")
            return []
        
        connection = self.get_connection()
        if not connection:
            return []
        
        try:
            cursor = connection.cursor()
            cursor.execute("""
                SELECT ml.mood, s.title, s.artist, ml.notes, ml.log_date
                FROM mood_logs ml
                JOIN songs s ON ml.song_id = s.song_id
                WHERE ml.user_id = %s
                ORDER BY ml.log_date DESC, ml.log_id DESC
                LIMIT %s
            """, (user_id, limit))
            
            results = cursor.fetchall()
            return results
        except Error as e:
            print(f"Error getting mood logs: {e}")
            return []
        finally:
            cursor.close()
            connection.close()
