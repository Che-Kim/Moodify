# Moodify - Personal Mood & Music Tracker

Moodify is a personal mood and music tracking application that helps you understand the relationship between your emotional states and the music you listen to. Track your daily moods, associate them with songs, and visualize your emotional patterns over time.

## Features

- **Mood Logging**: Log your daily moods with associated songs and optional notes
- **Song Management**: Automatically stores songs to avoid duplicates
- **Mood Analysis**: View frequency summaries of your different moods
- **Music Insights**: Discover which songs are most associated with specific moods
- **Data Visualization**: Create bar charts and pie charts to visualize your mood patterns
- **User Management**: Simple user system (currently single-user focused)

## Project Structure

```
Moodify/
├── main.py              # Main application with CLI interface
├── database.py          # Database operations and CRUD functions
├── visualization.py     # Chart creation using matplotlib
├── database_setup.py    # Database and table creation script
├── config.py            # Database configuration
├── requirements.txt     # Python dependencies
└── README.md           # This file
```

## Database Schema

### Users Table
- `user_id` (INT, Primary Key, Auto Increment)
- `username` (VARCHAR(50), Unique)

### Songs Table
- `song_id` (INT, Primary Key, Auto Increment)
- `title` (VARCHAR(100))
- `artist` (VARCHAR(100))
- Unique constraint on (title, artist)

### Mood Logs Table
- `log_id` (INT, Primary Key, Auto Increment)
- `user_id` (INT, Foreign Key to users)
- `song_id` (INT, Foreign Key to songs)
- `mood` (VARCHAR(50))
- `notes` (TEXT, Optional)
- `log_date` (DATE)

## Prerequisites

- Python 3.7+
- MySQL Server
- pip (Python package manager)

## Installation

1. **Clone or download the project files**

2. **Install Python dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up MySQL database**
   - Make sure MySQL server is running
   - Create a `.env` file in the project root with your database credentials:
     ```
     DB_HOST=localhost
     DB_USER=your_mysql_username
     DB_PASSWORD=your_mysql_password
     DB_PORT=3306
     ```
   - Or modify `config.py` directly with your database settings

4. **Run database setup**
   ```bash
   python database_setup.py
   ```

## Usage

1. **Start the application**
   ```bash
   python main.py
   ```

2. **Follow the interactive menu**
   - Enter your username (or use the default)
   - Choose from the available options:
     - Add Mood Entry
     - View Mood Summary
     - View Top Songs by Mood
     - View Recent Entries
     - Create Mood Charts
     - Exit

3. **Adding a mood entry**
   - Enter your mood (e.g., happy, sad, energetic, calm)
   - Provide song title and artist
   - Add optional notes
   - Specify date (or use today's date)

## Example Usage

```
WELCOME TO MOODIFY!
Your Personal Mood & Music Tracker
==================================================

Enter your username (or press Enter for 'default_user'): 

==================================================
MOODIFY MENU
==================================================
1. Add Mood Entry
2. View Mood Summary
3. View Top Songs by Mood
4. View Recent Entries
5. Create Mood Charts
6. Exit
==================================================

Enter your choice (1-6): 1

--- ADD MOOD ENTRY ---
Enter your mood (e.g., happy, sad, energetic, calm): happy
Enter song title: Bohemian Rhapsody
Enter artist name: Queen
Enter optional notes (press Enter to skip): Feeling great today!
Enter date (YYYY-MM-DD) or press Enter for today: 
Mood entry added successfully!
```

## Features in Detail

### Mood Logging
- Track daily moods with associated songs
- Add optional notes for context
- Automatic date tracking (with manual override option)

### Song Management
- Songs are stored once and reused
- Prevents duplicate song entries
- Links songs to mood logs via foreign keys

### Analysis & Visualization
- **Mood Summary**: See frequency of each mood
- **Top Songs**: Discover which songs are most associated with specific moods
- **Charts**: Visualize mood patterns with bar charts and pie charts

### Data Integrity
- Foreign key constraints ensure data consistency
- Unique constraints prevent duplicate songs
- Proper error handling for database operations

## Technical Implementation

- **Database**: MySQL with proper normalization
- **Python**: Object-oriented design with clear separation of concerns
- **Visualization**: Matplotlib for creating professional charts
- **Error Handling**: Comprehensive error handling for database operations
- **User Interface**: Simple command-line interface for easy use

## Future Enhancements

- Web interface using Flask
- Multi-user authentication
- Date range filtering
- Export functionality (CSV, JSON)
- Advanced analytics and trends
- Mobile app version

## Troubleshooting

### Database Connection Issues
- Verify MySQL server is running
- Check database credentials in `.env` file or `config.py`
- Ensure MySQL user has proper permissions

### Chart Display Issues
- Make sure you have a display environment (for remote servers, use `plt.savefig()` instead of `plt.show()`)
- Install required system dependencies for matplotlib

### Import Errors
- Verify all requirements are installed: `pip install -r requirements.txt`
- Check Python version compatibility

## Contributing

This is a learning project focused on Python and MySQL skills. Feel free to:
- Add new features
- Improve error handling
- Enhance the user interface
- Optimize database queries
- Add more visualization options

## License

This project is open source and available under the MIT License.

---

**Happy Mood Tracking! 🎵😊**
