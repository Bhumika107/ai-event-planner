"""
Quick test to verify the application works correctly
"""
import sys
import os

# Add the project root to the Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.planner import EventPlanner

def quick_test():
    """Quick test of the conversation flow"""
    print("🧪 Quick Test - Step by Step")
    print("=" * 40)
    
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
    print(f"📋 Details: {planner.event_details}")
    
    # Step 2: Attendees
    print(f"\n👤 You: 15 people")
    response, complete = planner.process_user_input("15 people")
    print(f"🤖 {response}")
    print(f"📊 State: {planner.conversation_state}")
    print(f"📋 Details: {planner.event_details}")
    
    # Step 3: Date
    print(f"\n👤 You: next Saturday")
    response, complete = planner.process_user_input("next Saturday")
    print(f"🤖 {response}")
    print(f"📊 State: {planner.conversation_state}")
    print(f"📋 Details: {planner.event_details}")
    
    # Step 4: Time
    print(f"\n👤 You: 7 PM")
    response, complete = planner.process_user_input("7 PM")
    print(f"🤖 {response}")
    print(f"📊 State: {planner.conversation_state}")
    print(f"📋 Details: {planner.event_details}")
    
    # Step 5: Location
    print(f"\n👤 You: New York")
    response, complete = planner.process_user_input("New York")
    print(f"🤖 {response}")
    print(f"📊 State: {planner.conversation_state}")
    print(f"📋 Details: {planner.event_details}")
    
    print("\n" + "=" * 40)
    print("✅ Test completed!")

if __name__ == "__main__":
    quick_test()
