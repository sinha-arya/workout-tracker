import gspread
from google.oauth2.service_account import Credentials
from datetime import datetime

class WorkoutSheets:
    """Handles connection to Google Sheets and data operations"""
    
    def __init__(self, credentials_file, sheet_id):
        """
        Initialize connection to Google Sheets
        
        Args:
            credentials_file: Path to credentials.json
            sheet_id: Google Sheet ID
        """
        self.sheet_id = sheet_id
        self.scopes = ['https://www.googleapis.com/auth/spreadsheets']
        
        # Authenticate with Google
        self.creds = Credentials.from_service_account_file(
            credentials_file,
            scopes=self.scopes
        )
        
        # Connect to Google Sheets
        self.client = gspread.authorize(self.creds)
        self.sheet = self.client.open_by_key(sheet_id)
        self.worksheet = self.sheet.worksheet(0)  # First worksheet
    
    def add_workout(self, date, exercise, duration, calories):
        """
        Add a workout entry to the Google Sheet
        
        Args:
            date: Date of workout (string or datetime)
            exercise: Type of exercise (string)
            duration: Duration in minutes (int)
            calories: Calories burned (int)
        """
        # Format date if it's a datetime object
        if isinstance(date, datetime):
            date = date.strftime("%m/%d/%Y")
        
        # Add row to sheet
        self.worksheet.append_row([date, exercise, duration, calories])
        print(f"✓ Logged: {exercise} - {duration} mins on {date}")
    
    def get_all_workouts(self):
        """Get all workout entries from the sheet"""
        records = self.worksheet.get_all_records()
        return records
    
    def get_stats(self):
        """Calculate stats from workout data"""
        records = self.get_all_workouts()
        
        if not records:
            return None
        
        total_duration = sum(int(record.get('Duration (mins)', 0)) for record in records)
        total_calories = sum(int(record.get('Calories', 0)) for record in records)
        total_workouts = len(records)
        
        stats = {
            'total_workouts': total_workouts,
            'total_duration': total_duration,
            'total_calories': total_calories,
            'avg_duration': total_duration / total_workouts if total_workouts > 0 else 0
        }
        
        return stats
    
    def print_stats(self):
        """Print workout statistics"""
        stats = self.get_stats()
        
        if not stats:
            print("No workouts logged yet.")
            return
        
        print("\n" + "="*50)
        print("WORKOUT STATISTICS")
        print("="*50)
        print(f"Total Workouts: {stats['total_workouts']}")
        print(f"Total Duration: {stats['total_duration']} minutes")
        print(f"Total Calories: {stats['total_calories']} calories")
        print(f"Average Duration: {stats['avg_duration']:.1f} minutes")
        print("="*50 + "\n")
