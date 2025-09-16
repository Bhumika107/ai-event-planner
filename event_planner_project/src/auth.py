"""
Authentication module for Google Calendar API
"""
import os
import pickle
from typing import Optional
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from config.config import Config


class GoogleCalendarAuth:
    """Handles Google Calendar API authentication and service creation"""
    
    def __init__(self):
        self.credentials: Optional[Credentials] = None
        self.service = None
    
    def authenticate(self) -> bool:
        """
        Authenticate with Google Calendar API
        Returns True if successful, False otherwise
        """
        try:
            # Check if token file exists
            if os.path.exists(Config.GOOGLE_TOKEN_FILE):
                with open(Config.GOOGLE_TOKEN_FILE, 'rb') as token:
                    self.credentials = pickle.load(token)
            
            # If there are no (valid) credentials available, let the user log in
            if not self.credentials or not self.credentials.valid:
                if self.credentials and self.credentials.expired and self.credentials.refresh_token:
                    self.credentials.refresh(Request())
                else:
                    if not os.path.exists(Config.GOOGLE_CREDENTIALS_FILE):
                        print(f"Error: {Config.GOOGLE_CREDENTIALS_FILE} not found.")
                        print("Please download your OAuth 2.0 credentials from Google Cloud Console")
                        print("and save them as 'credentials.json' in the project root.")
                        return False
                    
                    flow = InstalledAppFlow.from_client_secrets_file(
                        Config.GOOGLE_CREDENTIALS_FILE, 
                        Config.GOOGLE_CALENDAR_SCOPES
                    )
                    self.credentials = flow.run_local_server(port=0)
                
                # Save the credentials for the next run
                with open(Config.GOOGLE_TOKEN_FILE, 'wb') as token:
                    pickle.dump(self.credentials, token)
            
            # Build the service
            self.service = build('calendar', 'v3', credentials=self.credentials)
            return True
            
        except Exception as e:
            print(f"Authentication error: {str(e)}")
            return False
    
    def get_service(self):
        """Get the Google Calendar service instance"""
        if not self.service:
            if not self.authenticate():
                raise Exception("Failed to authenticate with Google Calendar API")
        return self.service
    
    def is_authenticated(self) -> bool:
        """Check if user is authenticated"""
        return self.service is not None
    
    def create_calendar_event(self, event_details: dict) -> Optional[dict]:
        """
        Create a calendar event
        Args:
            event_details: Dictionary containing event information
        Returns:
            Created event dict if successful, None otherwise
        """
        try:
            service = self.get_service()
            
            # Create the event
            event = service.events().insert(
                calendarId='primary',
                body=event_details
            ).execute()
            
            return event
            
        except Exception as e:
            print(f"Error creating calendar event: {str(e)}")
            return None
    
    def get_event_link(self, event: dict) -> str:
        """Get the Google Calendar link for an event using htmlLink if available"""
        if not event:
            return ""
        # Prefer the htmlLink provided by Google
        html_link = event.get('htmlLink')
        if html_link:
            return html_link
        # Fallback to building a link from the ID if needed
        event_id = event.get('id')
        return f"https://calendar.google.com/calendar/u/0/event?eid={event_id}" if event_id else ""
