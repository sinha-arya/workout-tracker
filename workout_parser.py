import re
from datetime import datetime

class WorkoutParser:
    """Parses natural language workout input"""
    
    # Calorie estimates for different exercises (per minute)
    CALORIE_MAP = {
        'running': 10,
        'walking': 4,
        'cycling': 8,
        'swimming': 11,
        'gym': 6,
        'lifting': 6,
        'yoga': 3,
        'pilates': 4,
        'dancing': 7,
        'cardio': 9,
        'hiit': 12,
        'stretching': 2,
        'tennis': 8,
        'basketball': 10,
        'soccer': 10
    }
    
    @staticmethod
    def parse_workout(input_text):
        """
        Parse natural language workout input
        
        Expected formats:
        - "30 min running today"
        - "45 minutes cycling"
        - "20 min gym workout"
        
        Returns:
            dict with keys: duration (int), exercise (str), date (str)
        """
        text = input_text.lower().strip()
        
        # Extract duration (e.g., "30 min", "45 minutes")
        duration_match = re.search(r'(\d+)\s*(?:min|minute)', text)
        if not duration_match:
            raise ValueError("Could not find duration. Use format: '30 min running'")
        
        duration = int(duration_match.group(1))
        
        # Extract exercise type
        exercise = None
        for activity in WorkoutParser.CALORIE_MAP.keys():
            if activity in text:
                exercise = activity.capitalize()
                break
        
        if not exercise:
            # If no recognized exercise, try to extract words before/after "min"
            pattern = r'(\w+)\s*(?:min|minute)'
            match = re.search(pattern, text)
            if match:
                exercise = match.group(1).capitalize()
            else:
                raise ValueError("Could not identify exercise type")
        
        # Determine date
        if 'today' in text:
            date = datetime.now().strftime("%m/%d/%Y")
        elif 'yesterday' in text:
            from datetime import timedelta
            date = (datetime.now() - timedelta(days=1)).strftime("%m/%d/%Y")
        else:
            date = datetime.now().strftime("%m/%d/%Y")
        
        # Calculate calories
        calories = WorkoutParser.calculate_calories(exercise.lower(), duration)
        
        return {
            'duration': duration,
            'exercise': exercise,
            'date': date,
            'calories': calories
        }
    
    @staticmethod
    def calculate_calories(exercise, duration):
        """Calculate estimated calories burned"""
        exercise_lower = exercise.lower()
        
        # Find matching exercise
        for key in WorkoutParser.CALORIE_MAP.keys():
            if key in exercise_lower:
                calories_per_min = WorkoutParser.CALORIE_MAP[key]
                return int(calories_per_min * duration)
        
        # Default if no match
        return int(6 * duration)
