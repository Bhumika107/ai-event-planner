"""
Test script to verify the conversation flow works correctly
"""
import sys
import os

# Add the project root to the Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.planner import EventPlanner

def test_conversation_flow():
    """Test the complete conversation flow"""
    print("🧪 Testing Conversation Flow")
    print("=" * 50)
    
    planner = EventPlanner()
    
    # Test inputs in order
    test_inputs = [
        ("birthday party", "event_type"),
        ("15 people", "attendees"), 
        ("next Saturday", "date"),
        ("7 PM", "time"),
        ("New York", "location")
    ]
    
    print("🤖 Starting conversation...")
    response = planner.start_conversation()
    print(f"🤖 {response}")
    
    for user_input, expected_state in test_inputs:
        print(f"\n👤 You: {user_input}")
        print(f"🔍 Expected state: {expected_state}")
        
        response, conversation_complete = planner.process_user_input(user_input)
        print(f"🤖 {response}")
        print(f"📊 Current state: {planner.conversation_state}")
        print(f"📋 Event details: {planner.event_details}")
        
        if conversation_complete:
            print("✅ Conversation completed!")
            break
    
    print("\n" + "=" * 50)
    print("📋 Final Event Details:")
    for key, value in planner.event_details.items():
        print(f"   {key}: {value}")
    
    print(f"\n📊 Final state: {planner.conversation_state}")
    
    # Test if all required fields are collected
    required_fields = ['event_type', 'attendees', 'date', 'time', 'location']
    missing_fields = [field for field in required_fields if field not in planner.event_details]
    
    if missing_fields:
        print(f"❌ Missing fields: {missing_fields}")
    else:
        print("✅ All required fields collected!")
    
    return len(missing_fields) == 0

def test_date_parsing():
    """Test date parsing functionality"""
    print("\n🧪 Testing Date Parsing")
    print("=" * 30)
    
    planner = EventPlanner()
    
    test_dates = [
        "next Saturday",
        "tomorrow", 
        "next Friday",
        "December 25th",
        "2024-12-25"
    ]
    
    for date_input in test_dates:
        parsed_date = planner._parse_date(date_input)
        print(f"Input: '{date_input}' → Parsed: {parsed_date}")

def test_time_parsing():
    """Test time parsing functionality"""
    print("\n🧪 Testing Time Parsing")
    print("=" * 30)
    
    planner = EventPlanner()
    
    test_times = [
        "7 PM",
        "7:30 PM",
        "19:30",
        "evening",
        "morning"
    ]
    
    for time_input in test_times:
        parsed_time = planner._parse_time(time_input)
        print(f"Input: '{time_input}' → Parsed: {parsed_time}")

def main():
    """Main test function"""
    print("🚀 AI Event Planner Conversation Test")
    print("=" * 60)
    
    # Test conversation flow
    flow_works = test_conversation_flow()
    
    # Test parsing functions
    test_date_parsing()
    test_time_parsing()
    
    print("\n" + "=" * 60)
    if flow_works:
        print("🎉 All tests passed! Conversation flow is working correctly.")
    else:
        print("❌ Some tests failed. Check the conversation flow.")

if __name__ == "__main__":
    main()
