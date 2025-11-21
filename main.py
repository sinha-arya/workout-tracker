#!/usr/bin/env python3
"""
Workout Tracker with Google Sheets Integration
Logs workouts using natural language input to a Google Sheet
"""

from google_sheets_handler import WorkoutSheets
from workout_parser import WorkoutParser
import sys

def main():
    """Main application"""
    
    # Configuration
    CREDENTIALS_FILE = 'credentials.json'
    SHEET_ID = '1K7P1A-YEwKaBdULC-lQKew-v9MtSnY43HfCdt6-1r_k'
    
    try:
        # Initialize Google Sheets connection
        print("Connecting to Google Sheets...")
        sheets = WorkoutSheets(CREDENTIALS_FILE, SHEET_ID)
        print("✓ Connected to 'My Workouts' sheet\n")
        
    except FileNotFoundError:
        print("Error: credentials.json not found in current directory.")
        print("Make sure you've saved the credentials file from Google Cloud Console.")
        sys.exit(1)
    except Exception as e:
        print(f"Error connecting to Google Sheets: {e}")
        sys.exit(1)
    
    # Main menu
    while True:
        print("\n" + "="*50)
        print("WORKOUT TRACKER")
        print("="*50)
        print("1. Log a workout")
        print("2. View stats")
        print("3. View all workouts")
        print("4. Exit")
        print("="*50)
        
        choice = input("Select option (1-4): ").strip()
        
        if choice == '1':
            log_workout(sheets)
        elif choice == '2':
            sheets.print_stats()
        elif choice == '3':
            view_workouts(sheets)
        elif choice == '4':
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

def log_workout(sheets):
    """Log a new workout"""
    print("\nLog a workout using natural language.")
    print("Examples:")
    print("  - '30 min running today'")
    print("  - '45 minutes cycling'")
    print("  - '20 min gym workout'\n")
    
    user_input = input("Enter your workout: ").strip()
    
    try:
        workout = WorkoutParser.parse_workout(user_input)
        sheets.add_workout(
            date=workout['date'],
            exercise=workout['exercise'],
            duration=workout['duration'],
            calories=workout['calories']
        )
        print(f"Calories burned: ~{workout['calories']} cal")
    except ValueError as e:
        print(f"Error: {e}")
    except Exception as e:
        print(f"Error logging workout: {e}")

def view_workouts(sheets):
    """Display all logged workouts"""
    print("\n" + "="*50)
    print("ALL WORKOUTS")
    print("="*50)
    
    workouts = sheets.get_all_workouts()
    
    if not workouts:
        print("No workouts logged yet.")
        return
    
    for i, workout in enumerate(workouts, 1):
        print(f"\n{i}. {workout.get('Date', 'N/A')}")
        print(f"   Exercise: {workout.get('Exercise', 'N/A')}")
        print(f"   Duration: {workout.get('Duration (mins)', 'N/A')} minutes")
        print(f"   Calories: {workout.get('Calories', 'N/A')} cal")
    
    print("\n" + "="*50)

if __name__ == "__main__":
    main()
