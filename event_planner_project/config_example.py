"""
Example configuration file for AI Event Planner
Copy this file to config/config.py and customize as needed
"""
import os
from typing import Optional

class Config:
    """Configuration class for the event planner application"""
    
    # Google Calendar API Configuration
    GOOGLE_CALENDAR_SCOPES = ['https://www.googleapis.com/auth/calendar']
    GOOGLE_CREDENTIALS_FILE = 'credentials.json'
    GOOGLE_TOKEN_FILE = 'token.json'
    
    # Google Maps API Configuration
    # Set your API key as an environment variable or replace with your actual key
    GOOGLE_MAPS_API_KEY: Optional[str] = os.getenv('GOOGLE_MAPS_API_KEY', 'your_api_key_here')
    GOOGLE_MAPS_PLACES_BASE_URL = 'https://maps.googleapis.com/maps/api/place'
    
    # Application Configuration
    APP_NAME = 'AI Event Planner'
    VERSION = '1.0.0'
    
    # Event Configuration
    DEFAULT_EVENT_DURATION_HOURS = 2
    DEFAULT_REMINDER_MINUTES = [60, 15]  # 1 hour and 15 minutes before
    
    @classmethod
    def validate_config(cls) -> bool:
        """Validate that all required configuration is present"""
        if not cls.GOOGLE_MAPS_API_KEY or cls.GOOGLE_MAPS_API_KEY == 'your_api_key_here':
            print("Warning: GOOGLE_MAPS_API_KEY not properly configured")
            print("Please set the environment variable or update the config file")
            return False
        return True
    
    @classmethod
    def get_google_maps_api_key(cls) -> str:
        """Get the Google Maps API key"""
        if not cls.GOOGLE_MAPS_API_KEY or cls.GOOGLE_MAPS_API_KEY == 'your_api_key_here':
            raise ValueError("Google Maps API key not configured. Please set GOOGLE_MAPS_API_KEY environment variable.")
        return cls.GOOGLE_MAPS_API_KEY
