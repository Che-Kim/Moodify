# Quick Setup Guide for Moodify

## Prerequisites
- Python 3.7 or higher
- MySQL Server running
- pip package manager

## Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

## Step 2: Configure Database
Create a `.env` file in the project root:
```
DB_HOST=localhost
DB_USER=your_mysql_username
DB_PASSWORD=your_mysql_password
DB_PORT=3306
```

Or modify `config.py` directly with your database settings.

## Step 3: Set Up Database
```bash
python database_setup.py
```

## Step 4: Run the Application
```bash
python main.py
```

## Step 5: Try the Demo (Optional)
```bash
python demo.py
```

## Troubleshooting

### If you get database connection errors:
1. Make sure MySQL server is running
2. Verify your database credentials
3. Check if MySQL user has proper permissions

### If charts don't display:
- Make sure you have a display environment
- For remote servers, modify visualization.py to use `plt.savefig()` instead of `plt.show()`

## Quick Test
1. Run `python main.py`
2. Enter a username (or press Enter for default)
3. Choose option 1 to add a mood entry
4. Enter: mood="happy", song="Bohemian Rhapsody", artist="Queen"
5. Choose option 2 to view your mood summary
6. Choose option 5 to create charts

That's it! You're now tracking your moods and music with Moodify! 🎵😊
