"""
Main application entry point for AI Event Planner
"""
import os
import sys
from datetime import datetime, timedelta
from typing import Optional

# Add the project root to the Python path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.auth import GoogleCalendarAuth
from src.planner import EventPlanner
from src.venue import VenueSearch
from config.config import Config


class AIEventPlanner:
    """Main application class for the AI Event Planner"""
    
    def __init__(self):
        self.auth = GoogleCalendarAuth()
        self.planner = EventPlanner()
        self.venue_search = VenueSearch()
        self.venues = []
        self.selected_venue = None
    
    def run(self):
        """Main application loop"""
        print("🚀 Starting AI Event Planner...")
        
        # Validate configuration
        if not Config.validate_config():
            print("⚠️  Configuration validation failed. Please check your API keys.")
            return
        
        # Authenticate with Google Calendar
        print("🔐 Authenticating with Google Calendar...")
        if not self.auth.authenticate():
            print("❌ Failed to authenticate with Google Calendar. Please check your credentials.")
            return
        
        print("✅ Authentication successful!")
        print("\n" + "="*50)
        
        # Start the conversation
        self._start_conversation_loop()
    
    def _start_conversation_loop(self):
        """Main conversation loop"""
        response = self.planner.start_conversation()
        print(f"\n🤖 {response}")
        
        while True:
            try:
                # Get user input
                user_input = input("\n👤 You: ").strip()
                
                if not user_input:
                    print("🤖 Please provide some input to continue.")
                    continue
                
                # Handle special commands
                if user_input.lower() in ['quit', 'exit', 'bye']:
                    print("🤖 Thank you for using AI Event Planner! Goodbye! 👋")
                    break
                elif user_input.lower() in ['restart', 'new event', 'start over']:
                    self._restart_conversation()
                    continue
                
                # Process the input
                response, conversation_complete = self.planner.process_user_input(user_input)
                print(f"\n🤖 {response}")
                
                # Handle venue search
                if self.planner.conversation_state == "venue_selection":
                    self._handle_venue_search()
                
                # Handle event creation
                elif conversation_complete:
                    self._create_event()
                    self._ask_for_another_event()
                
            except KeyboardInterrupt:
                print("\n\n🤖 Thank you for using AI Event Planner! Goodbye! 👋")
                break
            except Exception as e:
                print(f"\n❌ An error occurred: {str(e)}")
                print("🤖 Let's try again. What would you like to do?")
    
    def _handle_venue_search(self):
        """Handle venue search and selection"""
        try:
            event_details = self.planner.event_details
            location = event_details.get('location', '')
            event_type = event_details.get('event_type', '')
            
            print(f"\n🔍 Searching for venues in {location}...")
            
            # Search for venues
            self.venues = self.venue_search.search_venues(location, event_type)
            
            if self.venues:
                # Display venue suggestions
                suggestions = self.venue_search.format_venue_suggestions(
                    self.venues, location, event_type
                )
                print(f"\n🤖 {suggestions}")
                print("🤖 Please select a venue by entering the number (1, 2, or 3):")
                
                # Get venue selection
                while True:
                    try:
                        selection = input("\n👤 You: ").strip()
                        if selection in ['1', '2', '3']:
                            venue_index = int(selection) - 1
                            self.selected_venue = self.venues[venue_index]
                            self.planner.event_details['venue'] = self.selected_venue
                            
                            print(f"\n🤖 Great choice! You've selected: {self.selected_venue['name']}")
                            print("🤖 Would you like to add any additional details to your event? (e.g., reminders, notes, special requirements)")
                            self.planner.conversation_state = "additional_details"
                            break
                        else:
                            print("🤖 Please enter 1, 2, or 3 to select a venue.")
                    except ValueError:
                        print("🤖 Please enter a valid number (1, 2, or 3).")
            else:
                print(f"\n🤖 Sorry, I couldn't find any suitable venues in {location}.")
                print("🤖 Would you like to try a different location or add any additional details to your event?")
                self.planner.conversation_state = "additional_details"
                
        except Exception as e:
            print(f"\n❌ Error searching venues: {str(e)}")
            print("🤖 Let's continue without venue suggestions. Would you like to add any additional details?")
            self.planner.conversation_state = "additional_details"
    
    def _create_event(self):
        """Create the event in Google Calendar"""
        try:
            print("\n📅 Creating your event in Google Calendar...")
            
            # Get event details
            event_details = self.planner.get_event_details_for_calendar()
            
            # Create calendar event
            calendar_event = self._format_calendar_event(event_details)
            
            # Add to Google Calendar
            created_event = self.auth.create_calendar_event(calendar_event)
            
            if created_event and isinstance(created_event, dict):
                event_link = self.auth.get_event_link(created_event)
                event_id = created_event.get('id', 'unknown')
                print(f"\n✅ Event created successfully!")
                print(f"📅 Event ID: {event_id}")
                if event_link:
                    print(f"🔗 Calendar Link: {event_link}")
                
                # Display event summary
                self._display_event_summary(event_details)
            else:
                print("\n❌ Failed to create the event. Please try again.")
                
        except Exception as e:
            print(f"\n❌ Error creating event: {str(e)}")
    
    def _format_calendar_event(self, event_details: dict) -> dict:
        """Format event details for Google Calendar API"""
        start_datetime = event_details['start_datetime']
        end_datetime = event_details['end_datetime']
        
        # Format datetime for Google Calendar API
        start_time = start_datetime.isoformat() + 'Z'
        end_time = end_datetime.isoformat() + 'Z'
        
        # Create event description
        description = f"Event Type: {event_details.get('event_type', 'Not specified')}\n"
        description += f"Attendees: {event_details.get('attendees', 'Not specified')}\n"
        description += f"Location: {event_details.get('location', 'Not specified')}\n"
        
        if event_details.get('venue'):
            venue = event_details['venue']
            description += f"Venue: {venue['name']}\n"
            description += f"Address: {venue['address']}\n"
            if venue.get('phone') and venue['phone'] != 'Phone not available':
                description += f"Phone: {venue['phone']}\n"
            if venue.get('website') and venue['website'] != 'Website not available':
                description += f"Website: {venue['website']}\n"
        
        if event_details.get('additional_details'):
            description += f"\nAdditional Details: {event_details['additional_details']}\n"
        
        # Create the event
        calendar_event = {
            'summary': f"{event_details.get('event_type', 'Event')} - {event_details.get('attendees', 'Unknown')} attendees",
            'description': description,
            'start': {
                'dateTime': start_time,
                'timeZone': 'UTC',
            },
            'end': {
                'dateTime': end_time,
                'timeZone': 'UTC',
            },
            'reminders': {
                'useDefault': False,
                'overrides': [
                    {'method': 'popup', 'minutes': Config.DEFAULT_REMINDER_MINUTES[0]},
                    {'method': 'popup', 'minutes': Config.DEFAULT_REMINDER_MINUTES[1]},
                ],
            },
        }
        
        # Add location if venue is selected
        if event_details.get('venue'):
            calendar_event['location'] = event_details['venue']['address']
        
        return calendar_event
    
    def _display_event_summary(self, event_details: dict):
        """Display a summary of the created event"""
        print("\n" + "="*50)
        print("📋 **EVENT SUMMARY**")
        print("="*50)
        print(f"🎯 Event: {event_details.get('event_type', 'Not specified')}")
        print(f"👥 Attendees: {event_details.get('attendees', 'Not specified')}")
        print(f"📅 Date: {event_details['start_datetime'].strftime('%A, %B %d, %Y')}")
        print(f"🕐 Time: {event_details['start_datetime'].strftime('%I:%M %p')} - {event_details['end_datetime'].strftime('%I:%M %p')}")
        print(f"📍 Location: {event_details.get('location', 'Not specified')}")
        
        if event_details.get('venue'):
            venue = event_details['venue']
            print(f"🏢 Venue: {venue['name']}")
            print(f"📍 Address: {venue['address']}")
        
        if event_details.get('additional_details'):
            print(f"📝 Notes: {event_details['additional_details']}")
        
        print("="*50)
    
    def _ask_for_another_event(self):
        """Ask if user wants to plan another event"""
        print("\n🤖 Would you like to plan another event? (yes/no)")
        
        while True:
            try:
                response = input("\n👤 You: ").strip().lower()
                if response in ['yes', 'y', 'sure', 'ok']:
                    self._restart_conversation()
                    break
                elif response in ['no', 'n', 'quit', 'exit']:
                    print("🤖 Thank you for using AI Event Planner! Goodbye! 👋")
                    sys.exit(0)
                else:
                    print("🤖 Please answer with 'yes' or 'no'.")
            except KeyboardInterrupt:
                print("\n\n🤖 Thank you for using AI Event Planner! Goodbye! 👋")
                sys.exit(0)
    
    def _restart_conversation(self):
        """Restart the conversation for a new event"""
        self.planner.reset_conversation()
        self.venues = []
        self.selected_venue = None
        
        response = self.planner.start_conversation()
        print(f"\n🤖 {response}")


def main():
    """Main function to run the application"""
    try:
        app = AIEventPlanner()
        app.run()
    except Exception as e:
        print(f"❌ Application error: {str(e)}")
        print("Please check your configuration and try again.")


if __name__ == "__main__":
    main()
