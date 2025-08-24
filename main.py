from database import MoodifyDB
from visualization import create_mood_bar_chart, create_mood_pie_chart, display_mood_summary, display_top_songs
from datetime import date

def main():
    """Main application loop"""
    db = MoodifyDB()
    
    print("="*50)
    print("WELCOME TO MOODIFY!")
    print("Your Personal Mood & Music Tracker")
    print("="*50)
    
    # Get username (simple implementation)
    username = input("Enter your username (or press Enter for 'default_user'): ").strip()
    if not username:
        username = "default_user"
    
    # Check if user exists, create if not
    if not db.get_user_id(username):
        print(f"Creating new user: {username}")
        db.add_user(username)
    
    while True:
        print("\n" + "="*50)
        print("MOODIFY MENU")
        print("="*50)
        print("1. Add Mood Entry")
        print("2. View Mood Summary")
        print("3. View Top Songs by Mood")
        print("4. View Recent Entries")
        print("5. Create Mood Charts")
        print("6. Exit")
        print("="*50)
        
        choice = input("Enter your choice (1-6): ").strip()
        
        if choice == "1":
            add_mood_entry(db, username)
        elif choice == "2":
            view_mood_summary(db, username)
        elif choice == "3":
            view_top_songs(db, username)
        elif choice == "4":
            view_recent_entries(db, username)
        elif choice == "5":
            create_charts(db, username)
        elif choice == "6":
            print("Thank you for using Moodify! Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1-6.")

def add_mood_entry(db, username):
    """Add a new mood entry"""
    print("\n--- ADD MOOD ENTRY ---")
    
    # Get mood
    mood = input("Enter your mood (e.g., happy, sad, energetic, calm): ").strip().lower()
    if not mood:
        print("Mood cannot be empty!")
        return
    
    # Get song details
    song_title = input("Enter song title: ").strip()
    if not song_title:
        print("Song title cannot be empty!")
        return
    
    artist = input("Enter artist name: ").strip()
    if not artist:
        print("Artist name cannot be empty!")
        return
    
    # Get optional notes
    notes = input("Enter optional notes (press Enter to skip): ").strip()
    
    # Get date (optional, default to today)
    date_input = input("Enter date (YYYY-MM-DD) or press Enter for today: ").strip()
    log_date = None
    if date_input:
        try:
            log_date = date.fromisoformat(date_input)
        except ValueError:
            print("Invalid date format. Using today's date.")
            log_date = date.today()
    
    # Add the entry
    success = db.add_mood_log(username, song_title, artist, mood, notes, log_date)
    if success:
        print("Mood entry added successfully!")

def view_mood_summary(db, username):
    """View mood summary"""
    print("\n--- MOOD SUMMARY ---")
    mood_data = db.get_mood_summary(username)
    display_mood_summary(mood_data)

def view_top_songs(db, username):
    """View top songs for a specific mood"""
    print("\n--- TOP SONGS BY MOOD ---")
    
    # Get available moods first
    mood_data = db.get_mood_summary(username)
    if not mood_data:
        print("No mood data available.")
        return
    
    print("Available moods:")
    for i, (mood, count) in enumerate(mood_data, 1):
        print(f"{i}. {mood} ({count} entries)")
    
    try:
        choice = int(input("Select mood number: ")) - 1
        if 0 <= choice < len(mood_data):
            selected_mood = mood_data[choice][0]
            songs_data = db.get_top_songs_by_mood(username, selected_mood)
            display_top_songs(songs_data, selected_mood)
        else:
            print("Invalid choice!")
    except ValueError:
        print("Please enter a valid number!")

def view_recent_entries(db, username):
    """View recent mood entries"""
    print("\n--- RECENT ENTRIES ---")
    entries = db.get_mood_logs(username, limit=10)
    
    if not entries:
        print("No entries found.")
        return
    
    print(f"{'Date':<12} | {'Mood':<12} | {'Song':<30} | {'Artist':<20} | {'Notes':<20}")
    print("-" * 100)
    
    for mood, title, artist, notes, log_date in entries:
        notes_display = notes[:18] + "..." if len(notes) > 20 else notes
        title_display = title[:27] + "..." if len(title) > 30 else title
        artist_display = artist[:17] + "..." if len(artist) > 20 else artist
        
        print(f"{log_date:<12} | {mood:<12} | {title_display:<30} | {artist_display:<20} | {notes_display:<20}")

def create_charts(db, username):
    """Create mood visualization charts"""
    print("\n--- CREATE CHARTS ---")
    mood_data = db.get_mood_summary(username)
    
    if not mood_data:
        print("No mood data available to create charts.")
        return
    
    print("Available chart types:")
    print("1. Bar Chart (Mood Frequency)")
    print("2. Pie Chart (Mood Distribution)")
    print("3. Both Charts")
    
    choice = input("Select chart type (1-3): ").strip()
    
    if choice == "1":
        create_mood_bar_chart(mood_data)
    elif choice == "2":
        create_mood_pie_chart(mood_data)
    elif choice == "3":
        create_mood_bar_chart(mood_data)
        create_mood_pie_chart(mood_data)
    else:
        print("Invalid choice!")

if __name__ == "__main__":
    main()
