#!/usr/bin/env python3
"""
Demo script for Moodify - shows how to use the application programmatically
"""

from database import MoodifyDB
from visualization import create_mood_bar_chart, create_mood_pie_chart, display_mood_summary, display_top_songs
from datetime import date, timedelta

def run_demo():
    """Run a demonstration of Moodify features"""
    print("="*60)
    print("MOODIFY DEMO - Programmatic Usage Example")
    print("="*60)
    
    # Initialize database connection
    db = MoodifyDB()
    
    # Demo user
    username = "demo_user"
    
    # Create demo user if it doesn't exist
    if not db.get_user_id(username):
        print(f"Creating demo user: {username}")
        db.add_user(username)
    
    # Add some sample mood entries
    print("\n--- Adding Sample Mood Entries ---")
    
    sample_entries = [
        ("happy", "Bohemian Rhapsody", "Queen", "Feeling great today!", date.today()),
        ("energetic", "Eye of the Tiger", "Survivor", "Workout motivation", date.today()),
        ("calm", "Claire de Lune", "Debussy", "Relaxing evening", date.today() - timedelta(days=1)),
        ("happy", "Don't Stop Believin'", "Journey", "Road trip vibes", date.today() - timedelta(days=1)),
        ("sad", "Mad World", "Gary Jules", "Rainy day mood", date.today() - timedelta(days=2)),
        ("energetic", "Uptown Funk", "Mark Ronson ft. Bruno Mars", "Party time!", date.today() - timedelta(days=2)),
        ("calm", "Weightless", "Marconi Union", "Meditation music", date.today() - timedelta(days=3)),
        ("happy", "Happy", "Pharrell Williams", "Can't help but smile", date.today() - timedelta(days=3)),
        ("sad", "Hallelujah", "Jeff Buckley", "Emotional moment", date.today() - timedelta(days=4)),
        ("energetic", "Can't Stop", "Red Hot Chili Peppers", "High energy workout", date.today() - timedelta(days=4))
    ]
    
    for mood, title, artist, notes, log_date in sample_entries:
        success = db.add_mood_log(username, title, artist, mood, notes, log_date)
        if success:
            print(f"✓ Added: {mood} mood with '{title}' by {artist}")
        else:
            print(f"✗ Failed to add: {mood} mood with '{title}' by {artist}")
    
    # Display mood summary
    print("\n--- Mood Summary ---")
    mood_data = db.get_mood_summary(username)
    display_mood_summary(mood_data)
    
    # Show top songs for each mood
    print("\n--- Top Songs by Mood ---")
    for mood, count in mood_data:
        songs_data = db.get_top_songs_by_mood(username, mood)
        display_top_songs(songs_data, mood)
    
    # Show recent entries
    print("\n--- Recent Entries ---")
    entries = db.get_mood_logs(username, limit=5)
    if entries:
        print(f"{'Date':<12} | {'Mood':<12} | {'Song':<30} | {'Artist':<20}")
        print("-" * 80)
        for mood, title, artist, notes, log_date in entries:
            title_display = title[:27] + "..." if len(title) > 30 else title
            artist_display = artist[:17] + "..." if len(artist) > 20 else artist
            print(f"{log_date:<12} | {mood:<12} | {title_display:<30} | {artist_display:<20}")
    
    # Create visualizations
    print("\n--- Creating Charts ---")
    print("Creating bar chart...")
    create_mood_bar_chart(mood_data)
    
    print("Creating pie chart...")
    create_mood_pie_chart(mood_data)
    
    print("\nDemo completed! Check the generated charts.")
    print("="*60)

if __name__ == "__main__":
    run_demo()
