"""
Demo version of AI Event Planner to show conversation flow
"""
import sys
import os

# Add the project root to the Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.planner import EventPlanner

def demo_conversation():
    """Demo the conversation flow"""
    print("🎉 AI Event Planner Demo")
    print("=" * 50)
    print("This demo shows how the conversation flow works!")
    print("(Note: This won't create actual calendar events)")
    print("=" * 50)
    
    planner = EventPlanner()
    
    # Start conversation
    response = planner.start_conversation()
    print(f"\n🤖 {response}")
    
    # Demo conversation steps
    demo_inputs = [
        "birthday party",
        "20 people", 
        "next Saturday",
        "7 PM",
        "New York",
        "yes"
    ]
    
    for i, user_input in enumerate(demo_inputs, 1):
        print(f"\n👤 You: {user_input}")
        
        response, conversation_complete = planner.process_user_input(user_input)
        print(f"\n🤖 {response}")
        
        if conversation_complete:
            print("\n🎉 Conversation completed!")
            print("📋 Event Summary:")
            print(f"   Event Type: {planner.event_details.get('event_type', 'N/A')}")
            print(f"   Attendees: {planner.event_details.get('attendees', 'N/A')}")
            print(f"   Date: {planner.event_details.get('date', 'N/A')}")
            print(f"   Time: {planner.event_details.get('time', 'N/A')}")
            print(f"   Location: {planner.event_details.get('location', 'N/A')}")
            break
    
    print("\n" + "=" * 50)
    print("🎉 Demo completed!")
    print("\nTo use the full version:")
    print("1. Get Google Calendar credentials.json")
    print("2. Run: python src/main.py")
    print("3. The app will create real calendar events!")

if __name__ == "__main__":
    demo_conversation()
