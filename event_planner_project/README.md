# AI Event Planner

An intelligent event planning assistant that helps users schedule events and automatically adds them to Google Calendar with venue suggestions from Google Maps.

## Features

- 🤖 **Conversational Interface**: Natural language interaction for event planning
- 📅 **Google Calendar Integration**: Automatic event creation and scheduling
- 🗺️ **Venue Suggestions**: Smart venue recommendations using Google Maps Places API
- 🔐 **Secure Authentication**: OAuth 2.0 authentication with Google services
- 📱 **User-Friendly**: Intuitive step-by-step event planning process

## Prerequisites

- Python 3.7 or higher
- Google Cloud Platform account
- Google Maps API key
- Google Calendar API enabled

## Setup Instructions

### 1. Clone or Download the Project

```bash
git clone <repository-url>
cd event_planner_project
```

### 2. Create Virtual Environment

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate

# On macOS/Linux:
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Google Cloud Setup

#### Enable APIs
1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project or select an existing one
3. Enable the following APIs:
   - Google Calendar API
   - Google Maps Places API

#### Create OAuth 2.0 Credentials
1. Go to "Credentials" in the Google Cloud Console
2. Click "Create Credentials" → "OAuth 2.0 Client IDs"
3. Choose "Desktop application"
4. Download the credentials JSON file
5. Rename it to `credentials.json` and place it in the project root

#### Get Google Maps API Key
1. Go to "Credentials" in the Google Cloud Console
2. Click "Create Credentials" → "API Key"
3. Restrict the key to Google Maps Places API
4. Copy the API key

### 5. Environment Configuration

Set your Google Maps API key as an environment variable:

```bash
# On Windows (PowerShell):
$env:GOOGLE_MAPS_API_KEY="your_api_key_here"

# On Windows (Command Prompt):
set GOOGLE_MAPS_API_KEY=your_api_key_here

# On macOS/Linux:
export GOOGLE_MAPS_API_KEY="your_api_key_here"
```

### 6. Project Structure

```
event_planner_project/
├── src/
│   ├── main.py          # Main application entry point
│   ├── auth.py          # Google Calendar authentication
│   ├── planner.py       # Event planning logic
│   └── venue.py         # Venue search functionality
├── config/
│   └── config.py        # Configuration settings
├── credentials.json     # Google OAuth credentials (you need to add this)
├── requirements.txt     # Python dependencies
└── README.md           # This file
```

## Usage

### Running the Application

```bash
python src/main.py
```

### Example Conversation

```
🤖 Welcome to AI Event Planner!

I'm here to help you plan and schedule your event. What type of event would you like to plan?

👤 You: I want to plan a birthday party

🤖 Great! I'll help you plan a birthday party. How many people will be attending?

👤 You: 15 people

🤖 Perfect! 15 attendees. What date would you like to schedule this event?

👤 You: next Saturday

🤖 Excellent! Saturday, September 21, 2024. What time would you like the event to start?

👤 You: 7 PM

🤖 Perfect! 07:00 PM. What city or location would you like to host the event?

👤 You: New York

🤖 Great! New York it is. Let me search for suitable venues for your birthday party...

🔍 Searching for venues in New York...

🤖 Here are three venues in New York suitable for your birthday party:

1. **The Rooftop at Pier 17**
   📍 89 South St, New York, NY 10038, USA
   ⭐ Rating: 4.3
   📞 (212) 233-4800
   🌐 Website: https://www.pier17ny.com/

2. **The High Line Hotel**
   📍 180 10th Ave, New York, NY 10011, USA
   ⭐ Rating: 4.2
   📞 (212) 929-3888
   🌐 Website: https://www.thehighlinehotel.com/

3. **The Standard, High Line**
   📍 848 Washington St, New York, NY 10014, USA
   ⭐ Rating: 4.1
   📞 (212) 645-4646
   🌐 Website: https://www.standardhotels.com/

🤖 Please select a venue by entering the number (1, 2, or 3):

👤 You: 1

🤖 Great choice! You've selected: The Rooftop at Pier 17
🤖 Would you like to add any additional details to your event? (e.g., reminders, notes, special requirements)

👤 You: Please add a note about dietary restrictions

🤖 📋 **Event Summary:**

🎯 **Event Type:** birthday party
👥 **Attendees:** 15
📅 **Date:** Saturday, September 21, 2024
🕐 **Time:** 07:00 PM
📍 **Location:** New York
📝 **Additional Details:** Please add a note about dietary restrictions

Would you like me to create this event in your Google Calendar?

👤 You: yes

📅 Creating your event in Google Calendar...

✅ Event created successfully!
📅 Event ID: abc123def456
🔗 Calendar Link: https://calendar.google.com/calendar/event?eid=abc123def456

==================================================
📋 **EVENT SUMMARY**
==================================================
🎯 Event: birthday party
👥 Attendees: 15
📅 Date: Saturday, September 21, 2024
🕐 Time: 07:00 PM - 09:00 PM
📍 Location: New York
🏢 Venue: The Rooftop at Pier 17
📍 Address: 89 South St, New York, NY 10038, USA
📝 Notes: Please add a note about dietary restrictions
==================================================

🤖 Would you like to plan another event? (yes/no)
```

## Configuration

### Environment Variables

- `GOOGLE_MAPS_API_KEY`: Your Google Maps API key (required)

### Configuration Options

Edit `config/config.py` to customize:

- Default event duration
- Reminder settings
- API endpoints
- Application settings

## Troubleshooting

### Common Issues

1. **Authentication Error**
   - Ensure `credentials.json` is in the project root
   - Check that Google Calendar API is enabled
   - Verify OAuth 2.0 credentials are correct

2. **Venue Search Not Working**
   - Verify Google Maps API key is set correctly
   - Check that Google Maps Places API is enabled
   - Ensure API key has proper permissions

3. **Import Errors**
   - Make sure virtual environment is activated
   - Install all dependencies: `pip install -r requirements.txt`
   - Check Python version (3.7+ required)

### Error Messages

- `Configuration validation failed`: Check your API keys
- `Failed to authenticate`: Verify Google credentials
- `Error searching venues`: Check Maps API key and permissions

## API Limits

- Google Calendar API: 1,000,000 requests per day
- Google Maps Places API: Varies by plan (check your quota)

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Support

For support and questions:
- Check the troubleshooting section
- Review Google API documentation
- Open an issue in the repository

## Future Enhancements

- [ ] Integration with other calendar services
- [ ] Advanced venue filtering options
- [ ] Event templates and recurring events
- [ ] Email invitations
- [ ] Weather integration for outdoor events
- [ ] Budget tracking and cost estimation


