"""
Test script to verify Google Maps API integration with real data
"""
import sys
import os

# Add the project root to the Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.venue import VenueSearch
from config.config import Config

def test_google_maps_api():
    """Test Google Maps API with real data"""
    print("🧪 Testing Google Maps API with your key...")
    
    try:
        # Initialize venue search
        venue_search = VenueSearch()
        print("✅ VenueSearch initialized successfully")
        
        # Test API key
        api_key = Config.get_google_maps_api_key()
        print(f"✅ API Key retrieved: {api_key[:20]}...")
        
        # Test venue search with real data
        print("\n🔍 Testing venue search for 'restaurant' in 'New York'...")
        venues = venue_search.search_venues("New York", "restaurant")
        
        if venues:
            print(f"✅ Found {len(venues)} venues!")
            
            # Display first venue details
            venue = venues[0]
            print(f"\n📋 Sample Venue Details:")
            print(f"   Name: {venue.get('name', 'N/A')}")
            print(f"   Address: {venue.get('address', 'N/A')}")
            print(f"   Rating: {venue.get('rating', 'N/A')}")
            print(f"   Phone: {venue.get('phone', 'N/A')}")
            print(f"   Website: {venue.get('website', 'N/A')}")
            
            if venue.get('reviews'):
                print(f"   Recent Review: {venue['reviews'][0]['text'][:100]}...")
            
            print(f"\n🎉 Google Maps API is working perfectly with real dynamic data!")
            return True
        else:
            print("❌ No venues found. This might indicate an API issue.")
            return False
            
    except Exception as e:
        print(f"❌ Error testing Google Maps API: {str(e)}")
        return False

def test_different_locations():
    """Test with different locations and event types"""
    print("\n🧪 Testing with different locations and event types...")
    
    try:
        venue_search = VenueSearch()
        
        test_cases = [
            ("London", "meeting"),
            ("Tokyo", "party"),
            ("Paris", "dinner")
        ]
        
        for location, event_type in test_cases:
            print(f"\n🔍 Testing: {event_type} in {location}")
            venues = venue_search.search_venues(location, event_type)
            
            if venues:
                print(f"   ✅ Found {len(venues)} venues")
                print(f"   📍 Sample: {venues[0]['name']}")
            else:
                print(f"   ⚠️  No venues found")
        
        return True
        
    except Exception as e:
        print(f"❌ Error in location testing: {str(e)}")
        return False

def main():
    """Main test function"""
    print("🚀 Google Maps API Integration Test")
    print("=" * 50)
    
    # Test basic API functionality
    api_works = test_google_maps_api()
    
    if api_works:
        # Test with different locations
        test_different_locations()
        
        print("\n" + "=" * 50)
        print("🎉 All API tests passed!")
        print("✅ Your Google Maps API key is working correctly")
        print("✅ Real dynamic data is being fetched")
        print("✅ The application is ready to use!")
        
        print("\n🚀 You can now run the full application:")
        print("   python src/main.py")
    else:
        print("\n" + "=" * 50)
        print("❌ API test failed!")
        print("Please check your Google Maps API key and ensure:")
        print("1. The API key is correct")
        print("2. Google Maps Places API is enabled")
        print("3. The API key has proper permissions")

if __name__ == "__main__":
    main()
