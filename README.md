# Workout Tracker with Google Sheets Integration

An automated workout logging system that uses natural language input to record exercise data directly to a Google Sheet. Built with Python and Google Sheets API, this project demonstrates API integration, data automation, and workflow optimization.

## Project Overview

This application allows users to log workouts using conversational language (e.g., "30 min running today") and automatically records them in a Google Sheet. It's designed to simplify fitness tracking while showcasing technical skills in API integration and data handling.

## Features

- **Natural Language Input**: Log workouts using simple, conversational phrases
- **Automatic Calorie Estimation**: Estimates calories burned based on exercise type and duration
- **Google Sheets Integration**: Data syncs automatically to a cloud-based spreadsheet
- **Workout Statistics**: View aggregated statistics including total duration, calories, and workout counts
- **Multiple Exercise Types**: Supports running, cycling, swimming, gym, yoga, and more
- **Secure Credentials**: Uses Google Service Account for secure API authentication

## Project Structure

```
workout-tracker/
├── main.py                      # Main application and menu
├── google_sheets_handler.py     # Google Sheets API connection and operations
├── workout_parser.py            # Natural language parsing for workout input
├── credentials.json             # Google Service Account credentials (add manually)
├── requirements.txt             # Project dependencies
├── .gitignore                   # Git ignore rules
└── README.md                    # This file
```

## Technical Details

### Google Sheets API Integration
- Uses `gspread` library for Sheets API access
- Service Account authentication for secure, automated access
- Implements read and write operations for workout data

### Workout Parser
- Regex-based natural language processing
- Extracts duration, exercise type, and date from user input
- Calculates estimated calories using exercise-specific algorithms
- Supports formats: "30 min running", "45 minutes cycling", etc.

### Data Management
- Appends workout entries to Google Sheet
- Calculates aggregate statistics (total duration, calories, workout count)
- Retrieves and displays workout history

## Setup Instructions

### Prerequisites
- Python 3.7+
- Google Cloud Project with Sheets API enabled
- Service Account credentials JSON file

### Installation

1. Clone this repository
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Set up Google Sheets API:
   - Create a Google Cloud Project
   - Enable Google Sheets API
   - Create a Service Account
   - Download credentials as JSON
   - Save as `credentials.json` in this directory
   - Share your Google Sheet with the service account email

4. Update the sheet ID in `main.py`:
   - Open your Google Sheet
   - Copy the ID from the URL (between `/d/` and `/edit`)
   - Replace `SHEET_ID` in `main.py`

### Running the Application

```bash
python main.py
```

Follow the on-screen menu to:
1. Log workouts using natural language
2. View your workout statistics
3. View all logged workouts

### Example Usage

```
Enter your workout: 30 min running today
✓ Logged: Running - 30 mins on 11/21/2024
Calories burned: ~300 cal
```

## Key Skills Demonstrated

- **API Integration**: Secure connection to Google Sheets API
- **Data Automation**: Automated data entry from user input to cloud storage
- **Natural Language Processing**: Parsing conversational workout descriptions
- **Cloud Services**: Working with Google Cloud Platform
- **Secure Authentication**: Service Account credentials and permission management
- **Error Handling**: Robust exception handling for API and parsing errors
- **User Interface**: Interactive menu-driven application

## Supported Exercises

The parser recognizes these exercise types (with estimated calorie burn rates):
- Running (10 cal/min)
- Cycling (8 cal/min)
- Swimming (11 cal/min)
- Gym/Lifting (6 cal/min)
- Cardio (9 cal/min)
- HIIT (12 cal/min)
- Yoga (3 cal/min)
- Tennis (8 cal/min)
- And more...

## Technologies Used

- **Language**: Python 3.7+
- **Libraries**: gspread, google-auth, google-auth-httplib2
- **APIs**: Google Sheets API
- **Authentication**: Google Service Account
- **Data Storage**: Google Sheets

## Workflow

1. User inputs workout in natural language
2. WorkoutParser extracts duration, exercise type, and date
3. System calculates estimated calories burned
4. Data is automatically appended to Google Sheet
5. User can view statistics and workout history anytime

## Future Enhancements

- Weekly/monthly summary emails
- Photo-based exercise recognition
- Integration with fitness wearables (Fitbit, Apple Watch)
- Advanced analytics and trend visualization
- Personalized calorie burn rate calibration
- Export to fitness apps

## Author

Developed as a portfolio project demonstrating API integration, automation, and data pipeline skills.

## License

Open source for educational purposes.
