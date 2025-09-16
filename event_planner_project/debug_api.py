"""
Debug script to diagnose Google Maps API issues
"""
import requests
import sys
import os

# Add the project root to the Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from config.config import Config

def test_basic_api_call():
    """Test a basic Google Maps API call"""
    print("🧪 Testing basic Google Maps API call...")
    
    api_key = Config.get_google_maps_api_key()
    
    # Test with a simple text search
    url = "https://maps.googleapis.com/maps/api/place/textsearch/json"
    params = {
        'query': 'restaurant in New York',
        'key': api_key
    }
    
    try:
        print(f"🔗 Making request to: {url}")
        print(f"🔑 Using API key: {api_key[:20]}...")
        
        response = requests.get(url, params=params)
        print(f"📊 Response status: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print(f"📋 API Response status: {data.get('status')}")
            
            if data.get('status') == 'OK':
                results = data.get('results', [])
                print(f"✅ Found {len(results)} results!")
                
                if results:
                    first_result = results[0]
                    print(f"📍 First result: {first_result.get('name', 'N/A')}")
                    print(f"📍 Address: {first_result.get('formatted_address', 'N/A')}")
                    print(f"⭐ Rating: {first_result.get('rating', 'N/A')}")
                
                return True
            else:
                print(f"❌ API Error: {data.get('status')}")
                print(f"📝 Error message: {data.get('error_message', 'No error message')}")
                return False
        else:
            print(f"❌ HTTP Error: {response.status_code}")
            print(f"📝 Response: {response.text}")
            return False
            
    except Exception as e:
        print(f"❌ Exception: {str(e)}")
        return False

def test_place_details():
    """Test Place Details API"""
    print("\n🧪 Testing Place Details API...")
    
    api_key = Config.get_google_maps_api_key()
    
    # Use a known place ID for testing
    place_id = "ChIJN1t_tDeuEmsRUsoyG83frY4"  # Google's NYC office
    
    url = "https://maps.googleapis.com/maps/api/place/details/json"
    params = {
        'place_id': place_id,
        'key': api_key,
        'fields': 'name,formatted_address,rating'
    }
    
    try:
        response = requests.get(url, params=params)
        print(f"📊 Response status: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print(f"📋 API Response status: {data.get('status')}")
            
            if data.get('status') == 'OK':
                result = data.get('result', {})
                print(f"✅ Place Details working!")
                print(f"📍 Name: {result.get('name', 'N/A')}")
                print(f"📍 Address: {result.get('formatted_address', 'N/A')}")
                return True
            else:
                print(f"❌ API Error: {data.get('status')}")
                print(f"📝 Error message: {data.get('error_message', 'No error message')}")
                return False
        else:
            print(f"❌ HTTP Error: {response.status_code}")
            return False
            
    except Exception as e:
        print(f"❌ Exception: {str(e)}")
        return False

def main():
    """Main debug function"""
    print("🚀 Google Maps API Debug Tool")
    print("=" * 50)
    
    # Test basic API call
    basic_works = test_basic_api_call()
    
    # Test place details
    details_works = test_place_details()
    
    print("\n" + "=" * 50)
    print("📋 DIAGNOSIS SUMMARY:")
    
    if basic_works and details_works:
        print("🎉 Both APIs are working correctly!")
        print("✅ Your API key has proper permissions")
        print("✅ Google Maps Places API is enabled")
    elif basic_works:
        print("⚠️  Text Search works, but Place Details might have issues")
    elif details_works:
        print("⚠️  Place Details works, but Text Search might have issues")
    else:
        print("❌ Both APIs are failing")
        print("\n🔧 TROUBLESHOOTING STEPS:")
        print("1. Check if Google Maps Places API is enabled in Google Cloud Console")
        print("2. Verify your API key has no restrictions")
        print("3. Ensure billing is enabled for your Google Cloud project")
        print("4. Check if you've exceeded the free tier quota")
        print("5. Verify the API key is correct")

if __name__ == "__main__":
    main()
