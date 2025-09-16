"""
Debug conversation flow to find the issue
"""
import sys
import os

# Add the project root to the Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.planner import EventPlanner

def debug_conversation():
    """Debug the conversation flow step by step"""
    print("🔍 Debug Conversation Flow")
    print("=" * 50)
    
    planner = EventPlanner()
    
    # Start conversation
    response = planner.start_conversation()
    print(f"🤖 {response}")
    print(f"📊 State: {planner.conversation_state}")
    
    # Step 1: Event type
    print(f"\n👤 You: birthday party")
    response, complete = planner.process_user_input("birthday party")
    print(f"🤖 {response}")
    print(f"📊 State: {planner.conversation_state}")
    
    # Step 2: Attendees
    print(f"\n👤 You: 15 people")
    response, complete = planner.process_user_input("15 people")
    print(f"🤖 {response}")
    print(f"📊 State: {planner.conversation_state}")
    
    # Step 3: Date
    print(f"\n👤 You: next Saturday")
    print(f"🔍 Before processing - State: {planner.conversation_state}")
    response, complete = planner.process_user_input("next Saturday")
    print(f"🤖 {response}")
    print(f"📊 After processing - State: {planner.conversation_state}")
    print(f"📋 Details: {planner.event_details}")
    
    # Check what happened
    if planner.conversation_state == "venue_selection":
        print("❌ PROBLEM: State changed to venue_selection when it should be time!")
        print("🔍 This means the location handler was called instead of time handler")
    elif planner.conversation_state == "time":
        print("✅ GOOD: State is still time, as expected")
    else:
        print(f"⚠️  UNEXPECTED: State is {planner.conversation_state}")

if __name__ == "__main__":
    debug_conversation()
