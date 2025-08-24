import matplotlib.pyplot as plt
import numpy as np

def create_mood_bar_chart(mood_data):
    """Create a bar chart showing mood frequency"""
    if not mood_data:
        print("No mood data to visualize")
        return
    
    moods = [item[0] for item in mood_data]
    counts = [item[1] for item in mood_data]
    
    plt.figure(figsize=(10, 6))
    bars = plt.bar(moods, counts, color='skyblue', edgecolor='navy', alpha=0.7)
    
    # Add value labels on top of bars
    for bar, count in zip(bars, counts):
        plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.1, 
                str(count), ha='center', va='bottom', fontweight='bold')
    
    plt.title('Mood Frequency Analysis', fontsize=16, fontweight='bold')
    plt.xlabel('Moods', fontsize=12)
    plt.ylabel('Frequency', fontsize=12)
    plt.xticks(rotation=45, ha='right')
    plt.grid(axis='y', alpha=0.3)
    plt.tight_layout()
    
    plt.show()

def create_mood_pie_chart(mood_data):
    """Create a pie chart showing mood distribution"""
    if not mood_data:
        print("No mood data to visualize")
        return
    
    moods = [item[0] for item in mood_data]
    counts = [item[1] for item in mood_data]
    
    # Create colors for each mood
    colors = plt.cm.Set3(np.linspace(0, 1, len(moods)))
    
    plt.figure(figsize=(8, 8))
    wedges, texts, autotexts = plt.pie(counts, labels=moods, autopct='%1.1f%%', 
                                       colors=colors, startangle=90)
    
    # Make the percentage labels bold
    for autotext in autotexts:
        autotext.set_color('white')
        autotext.set_fontweight('bold')
    
    plt.title('Mood Distribution', fontsize=16, fontweight='bold')
    plt.axis('equal')
    plt.tight_layout()
    
    plt.show()

def display_mood_summary(mood_data):
    """Display mood summary in a formatted way"""
    if not mood_data:
        print("No mood data available")
        return
    
    print("\n" + "="*50)
    print("MOOD SUMMARY")
    print("="*50)
    
    total_entries = sum(count for _, count in mood_data)
    
    for mood, count in mood_data:
        percentage = (count / total_entries) * 100
        print(f"{mood:15} | {count:3} entries | {percentage:5.1f}%")
    
    print("="*50)
    print(f"Total entries: {total_entries}")
    print("="*50)

def display_top_songs(songs_data, mood):
    """Display top songs for a specific mood"""
    if not songs_data:
        print(f"No songs found for mood: {mood}")
        return
    
    print(f"\n" + "="*60)
    print(f"TOP SONGS FOR MOOD: {mood.upper()}")
    print("="*60)
    
    for i, (title, artist, count) in enumerate(songs_data, 1):
        print(f"{i:2}. {title:30} | {artist:20} | {count} times")
    
    print("="*60)
