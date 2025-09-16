"""
Event planning logic and conversational interface
"""
import re
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Tuple
from dateutil import parser as date_parser
import pytz
from config.config import Config


class EventPlanner:
    """Handles the conversational event planning logic"""
    
    def __init__(self):
        self.event_details = {}
        self.conversation_state = "greeting"
        self.required_fields = ['event_type', 'attendees', 'date', 'time', 'location']
    
    def start_conversation(self) -> str:
        """Initialize the conversation"""
        self.conversation_state = "greeting"
        self.event_details = {}
        return f"🎉 Welcome to {Config.APP_NAME}!\n\nI'm here to help you plan and schedule your event. What type of event would you like to plan?"
    
    def process_user_input(self, user_input: str) -> Tuple[str, bool]:
        """
        Process user input and return response
        Args:
            user_input: User's input text
        Returns:
            Tuple of (response_message, conversation_complete)
        """
        try:
            user_input = user_input.strip().lower()
            
            if self.conversation_state == "greeting":
                return self._handle_event_type(user_input)
            
            elif self.conversation_state == "event_type":
                return self._handle_attendees(user_input)
            
            elif self.conversation_state == "attendees":
                return self._handle_date(user_input)
            
            elif self.conversation_state == "date":
                return self._handle_time(user_input)
            
            elif self.conversation_state == "time":
                return self._handle_time(user_input)
            
            elif self.conversation_state == "location":
                return self._handle_location(user_input)
            
            elif self.conversation_state == "venue_selection":
                return self._handle_additional_details(user_input)
            
            elif self.conversation_state == "additional_details":
                return self._handle_additional_details(user_input)
            
            elif self.conversation_state == "awaiting_notes":
                return self._handle_notes_input(user_input)
            
            elif self.conversation_state == "confirmation":
                return self._handle_confirmation(user_input)
            
            else:
                return "I'm not sure how to help with that. Let's start over!", False
        
        except Exception as e:
            return f"I encountered an error: {str(e)}. Let's try again!", False
    
    def _handle_event_type(self, user_input: str) -> Tuple[str, bool]:
        """Handle event type input"""
        # Extract event type from user input
        event_type = self._extract_event_type(user_input)
        if event_type:
            self.event_details['event_type'] = event_type
            self.conversation_state = "attendees"
            return f"Great! I'll help you plan a {event_type}. How many people will be attending?", False
        else:
            return "I'd love to help! What type of event are you planning? (e.g., meeting, dinner, party, conference)", False
    
    def _handle_attendees(self, user_input: str) -> Tuple[str, bool]:
        """Handle number of attendees input"""
        attendees = self._extract_number(user_input)
        if attendees and attendees > 0:
            self.event_details['attendees'] = attendees
            self.conversation_state = "date"
            return f"Perfect! {attendees} attendees. What date would you like to schedule this event?", False
        else:
            return "Please tell me how many people will be attending (e.g., '10 people' or just '10')", False
    
    def _handle_date(self, user_input: str) -> Tuple[str, bool]:
        """Handle date input"""
        date = self._parse_date(user_input)
        if date:
            self.event_details['date'] = date
            self.conversation_state = "time"
            return f"Excellent! {date.strftime('%A, %B %d, %Y')}. What time would you like the event to start?", False
        else:
            return "Please provide a date for your event (e.g., 'tomorrow', 'next Friday', 'December 25th', or '2024-01-15')", False
    
    def _handle_time(self, user_input: str) -> Tuple[str, bool]:
        """Handle time input"""
        time = self._parse_time(user_input)
        if time:
            self.event_details['time'] = time
            self.conversation_state = "location"
            return f"Perfect! {time.strftime('%I:%M %p')}. What city or location would you like to host the event?", False
        else:
            # Check if it might be a date instead
            date = self._parse_date(user_input)
            if date:
                self.event_details['date'] = date
                # Stay in time state and ask for time again
                return f"Great! {date.strftime('%A, %B %d, %Y')}. What time would you like the event to start?", False
            else:
                return "Please provide a time for your event (e.g., '2 PM', '14:30', 'evening', 'morning')", False
    
    def _handle_location(self, user_input: str) -> Tuple[str, bool]:
        """Handle location input"""
        location = user_input.strip()
        if location:
            self.event_details['location'] = location
            self.conversation_state = "venue_selection"
            return f"Great! {location} it is. Let me search for suitable venues for your {self.event_details['event_type']}...", False
        else:
            return "Please tell me the city or location where you'd like to host the event", False
    
    def _handle_venue_selection(self, user_input: str) -> Tuple[str, bool]:
        """Handle venue selection - this will be called after venue search"""
        # This method will be called by the main application after venue search
        self.conversation_state = "additional_details"
        return "Would you like to add notes? (yes to type notes, no to create now)", False
    
    def _handle_additional_details(self, user_input: str) -> Tuple[str, bool]:
        """Handle additional event details prompt and branching"""
        normalized = user_input.strip().lower() if user_input else ""
        # If user explicitly says yes → prompt for notes
        if normalized in ["yes", "y"]:
            self.conversation_state = "awaiting_notes"
            return "Please type the notes you'd like to add:", False
        # If user says no → create immediately
        if normalized in ["no", "n", "nope"]:
            # Proceed to create immediately
            return "Okay, creating your event now...", True
        # Any other non-empty text here counts as notes → create immediately
        if user_input and user_input.strip():
            self.event_details['additional_details'] = user_input.strip()
            return "Got it. Creating your event now...", True
        # If empty, ask again
        return "Would you like to add notes? (yes to type notes, no to create now)", False
    
    def _handle_notes_input(self, user_input: str) -> Tuple[str, bool]:
        """Capture notes text and proceed to create the event"""
        if user_input and user_input.strip():
            self.event_details['additional_details'] = user_input.strip()
        # After capturing notes, proceed to create immediately
        return "Thanks. Creating your event now...", True
    
    def _handle_confirmation(self, user_input: str) -> Tuple[str, bool]:
        """Handle final confirmation"""
        if any(word in user_input for word in ['yes', 'y', 'confirm', 'proceed', 'create']):
            return "Perfect! I'll create your event now.", True
        elif any(word in user_input for word in ['no', 'n', 'cancel', 'stop']):
            return "No problem! Let's start over with a new event.", False
        else:
            return "Please confirm: Would you like me to create this event? (yes/no)", False
    
    def _extract_event_type(self, text: str) -> Optional[str]:
        """Extract event type from user input"""
        event_types = [
            'meeting', 'dinner', 'party', 'conference', 'wedding', 'birthday',
            'corporate', 'social', 'networking', 'lunch', 'breakfast', 'brunch',
            'celebration', 'gathering', 'seminar', 'workshop', 'training'
        ]
        
        for event_type in event_types:
            if event_type in text:
                return event_type
        
        # If no specific type found, return the first few words
        words = text.split()[:3]
        return ' '.join(words) if words else None
    
    def _extract_number(self, text: str) -> Optional[int]:
        """Extract number from user input"""
        # Look for numbers in the text
        numbers = re.findall(r'\d+', text)
        if numbers:
            return int(numbers[0])
        return None
    
    def _parse_date(self, text: str) -> Optional[datetime]:
        """Parse date from user input"""
        try:
            # Handle relative dates
            today = datetime.now()
            text_lower = text.lower()
            
            if 'today' in text_lower:
                return today
            elif 'tomorrow' in text_lower:
                return today + timedelta(days=1)
            elif 'next week' in text_lower:
                return today + timedelta(weeks=1)
            elif 'next month' in text_lower:
                return today + timedelta(days=30)
            elif 'next saturday' in text_lower:
                days_ahead = 5 - today.weekday()  # Saturday is 5
                if days_ahead <= 0:  # Target day already happened this week
                    days_ahead += 7
                return today + timedelta(days=days_ahead)
            elif 'next sunday' in text_lower:
                days_ahead = 6 - today.weekday()  # Sunday is 6
                if days_ahead <= 0:  # Target day already happened this week
                    days_ahead += 7
                return today + timedelta(days=days_ahead)
            elif 'next friday' in text_lower:
                days_ahead = 4 - today.weekday()  # Friday is 4
                if days_ahead <= 0:  # Target day already happened this week
                    days_ahead += 7
                return today + timedelta(days=days_ahead)
            
            # Try to parse with dateutil
            parsed_date = date_parser.parse(text, fuzzy=True)
            
            # If the parsed date is in the past, assume next year
            if parsed_date < today:
                parsed_date = parsed_date.replace(year=today.year + 1)
            
            return parsed_date
            
        except Exception:
            return None
    
    def _parse_time(self, text: str) -> Optional[datetime]:
        """Parse time from user input"""
        try:
            # Handle common time expressions
            text_lower = text.lower()
            
            if 'morning' in text_lower:
                return datetime.now().replace(hour=9, minute=0, second=0, microsecond=0)
            elif 'afternoon' in text_lower:
                return datetime.now().replace(hour=14, minute=0, second=0, microsecond=0)
            elif 'evening' in text_lower:
                return datetime.now().replace(hour=18, minute=0, second=0, microsecond=0)
            elif 'night' in text_lower:
                return datetime.now().replace(hour=20, minute=0, second=0, microsecond=0)
            
            # Handle specific time formats
            import re
            
            # Match patterns like "7 PM", "7:30 PM", "19:30", etc.
            time_patterns = [
                r'(\d{1,2}):(\d{2})\s*(am|pm)?',  # 7:30 PM or 19:30
                r'(\d{1,2})\s*(am|pm)',           # 7 PM
                r'(\d{1,2})',                     # 7 (assume PM if > 12)
            ]
            
            for pattern in time_patterns:
                match = re.search(pattern, text_lower)
                if match:
                    groups = match.groups()
                    hour = int(groups[0])
                    minute = int(groups[1]) if groups[1] and groups[1].isdigit() else 0
                    period = groups[2] if len(groups) > 2 and groups[2] else None
                    
                    # Convert to 24-hour format
                    if period == 'pm' and hour != 12:
                        hour += 12
                    elif period == 'am' and hour == 12:
                        hour = 0
                    elif not period and hour > 12:  # Assume PM if no period and > 12
                        pass  # Already in 24-hour format
                    elif not period and hour <= 12:  # Assume PM if no period and <= 12
                        hour += 12
                    
                    return datetime.now().replace(hour=hour, minute=minute, second=0, microsecond=0)
            
            # Try to parse with dateutil as fallback, but only if it looks like a time
            if any(keyword in text_lower for keyword in ['am', 'pm', ':', 'morning', 'afternoon', 'evening', 'night']):
                parsed_time = date_parser.parse(text, fuzzy=True)
                return parsed_time
            
            return None
            
        except Exception:
            return None
    
    def _generate_confirmation_message(self) -> str:
        """Generate confirmation message with event details"""
        details = self.event_details
        
        message = "📋 **Event Summary:**\n\n"
        message += f"🎯 **Event Type:** {details.get('event_type', 'Not specified')}\n"
        message += f"👥 **Attendees:** {details.get('attendees', 'Not specified')}\n"
        message += f"📅 **Date:** {details.get('date', 'Not specified').strftime('%A, %B %d, %Y') if isinstance(details.get('date'), datetime) else 'Not specified'}\n"
        message += f"🕐 **Time:** {details.get('time', 'Not specified').strftime('%I:%M %p') if isinstance(details.get('time'), datetime) else 'Not specified'}\n"
        message += f"📍 **Location:** {details.get('location', 'Not specified')}\n"
        
        if details.get('additional_details'):
            message += f"📝 **Additional Details:** {details['additional_details']}\n"
        
        message += "\nWould you like me to create this event in your Google Calendar?"
        
        return message
    
    def get_event_details_for_calendar(self) -> Dict:
        """Get formatted event details for Google Calendar"""
        details = self.event_details.copy()
        
        # Combine date and time
        if 'date' in details and 'time' in details:
            start_datetime = details['date'].replace(
                hour=details['time'].hour,
                minute=details['time'].minute,
                second=0,
                microsecond=0
            )
            
            # Add default duration
            end_datetime = start_datetime + timedelta(hours=Config.DEFAULT_EVENT_DURATION_HOURS)
            
            details['start_datetime'] = start_datetime
            details['end_datetime'] = end_datetime
        
        return details
    
    def reset_conversation(self):
        """Reset the conversation state"""
        self.conversation_state = "greeting"
        self.event_details = {}
    
    def is_conversation_complete(self) -> bool:
        """Check if all required information has been gathered"""
        return all(field in self.event_details for field in self.required_fields)
