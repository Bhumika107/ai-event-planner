"""
Venue search module using Google Maps Places API
"""
import requests
from typing import List, Dict, Optional
from config.config import Config


class VenueSearch:
    """Handles venue search using Google Maps Places API"""
    
    def __init__(self):
        self.api_key = Config.get_google_maps_api_key()
        self.base_url = Config.GOOGLE_MAPS_PLACES_BASE_URL
    
    def search_venues(self, location: str, event_type: str, radius: int = 10000) -> List[Dict]:
        """
        Search for venues based on location and event type
        Args:
            location: City or location to search in
            event_type: Type of event (e.g., 'restaurant', 'conference center', 'party venue')
            radius: Search radius in meters (default: 10000m = 10km)
        Returns:
            List of venue dictionaries
        """
        try:
            # Map event types to Google Places types
            place_types = self._map_event_type_to_place_type(event_type)
            
            venues = []
            seen_place_ids = set()
            
            for place_type in place_types:
                # Search for places using text search
                search_url = f"{self.base_url}/textsearch/json"
                params = {
                    'query': f"{place_type} in {location}",
                    'key': self.api_key,
                    'radius': radius,
                    'type': place_type if place_type in ['restaurant', 'bar', 'hotel'] else None
                }
                
                # Remove None values from params
                params = {k: v for k, v in params.items() if v is not None}
                
                response = requests.get(search_url, params=params)
                response.raise_for_status()
                
                data = response.json()
                
                if data.get('status') == 'OK':
                    for place in data.get('results', []):
                        place_id = place.get('place_id')
                        if place_id and place_id not in seen_place_ids:
                            venue = self._format_venue_data(place)
                            if venue:
                                venues.append(venue)
                                seen_place_ids.add(place_id)
                                
                                # If we have enough venues, break
                                if len(venues) >= 3:
                                    break
                
                # If we have enough venues, break
                if len(venues) >= 3:
                    break
            
            # If we don't have enough venues, try a broader search
            if len(venues) < 3:
                broader_search_url = f"{self.base_url}/textsearch/json"
                broader_params = {
                    'query': f"event venue {location}",
                    'key': self.api_key,
                    'radius': radius
                }
                
                response = requests.get(broader_search_url, params=broader_params)
                response.raise_for_status()
                
                data = response.json()
                
                if data.get('status') == 'OK':
                    for place in data.get('results', []):
                        place_id = place.get('place_id')
                        if place_id and place_id not in seen_place_ids:
                            venue = self._format_venue_data(place)
                            if venue:
                                venues.append(venue)
                                seen_place_ids.add(place_id)
                                
                                if len(venues) >= 3:
                                    break
            
            return venues[:3]  # Return top 3 venues
            
        except requests.RequestException as e:
            print(f"Error searching venues: {str(e)}")
            return []
        except Exception as e:
            print(f"Unexpected error in venue search: {str(e)}")
            return []
    
    def _map_event_type_to_place_type(self, event_type: str) -> List[str]:
        """
        Map event types to Google Places API types
        Args:
            event_type: User-specified event type
        Returns:
            List of Google Places types
        """
        event_type_lower = event_type.lower()
        
        # Mapping of event types to Google Places types
        type_mapping = {
            'meeting': ['conference_center', 'business_center', 'cafe'],
            'dinner': ['restaurant', 'fine_dining', 'casual_dining'],
            'party': ['night_club', 'bar', 'event_venue'],
            'conference': ['conference_center', 'convention_center', 'business_center'],
            'wedding': ['wedding_venue', 'event_venue', 'banquet_hall'],
            'birthday': ['restaurant', 'event_venue', 'entertainment_venue'],
            'corporate': ['conference_center', 'business_center', 'hotel'],
            'social': ['restaurant', 'bar', 'entertainment_venue'],
            'networking': ['restaurant', 'bar', 'conference_center']
        }
        
        # Find matching types
        for key, types in type_mapping.items():
            if key in event_type_lower:
                return types
        
        # Default fallback
        return ['restaurant', 'event_venue', 'conference_center']
    
    def _format_venue_data(self, place_data: Dict) -> Optional[Dict]:
        """
        Format venue data from Google Places API response
        Args:
            place_data: Raw place data from API
        Returns:
            Formatted venue dictionary or None if invalid
        """
        try:
            venue = {
                'name': place_data.get('name', 'Unknown Venue'),
                'address': place_data.get('formatted_address', 'Address not available'),
                'rating': place_data.get('rating', 'No rating available'),
                'price_level': place_data.get('price_level', 'Price not available'),
                'place_id': place_data.get('place_id', ''),
                'types': place_data.get('types', [])
            }
            
            # Get additional details if place_id is available
            if venue['place_id']:
                details = self._get_venue_details(venue['place_id'])
                if details:
                    venue.update(details)
            
            return venue
            
        except Exception as e:
            print(f"Error formatting venue data: {str(e)}")
            return None
    
    def _get_venue_details(self, place_id: str) -> Optional[Dict]:
        """
        Get additional venue details using place_id
        Args:
            place_id: Google Places place ID
        Returns:
            Additional venue details or None
        """
        try:
            details_url = f"{self.base_url}/details/json"
            params = {
                'place_id': place_id,
                'key': self.api_key,
                'fields': 'formatted_phone_number,website,opening_hours,reviews,price_level,rating,user_ratings_total,photos,url'
            }
            
            response = requests.get(details_url, params=params)
            response.raise_for_status()
            
            data = response.json()
            
            if data.get('status') == 'OK':
                result = data.get('result', {})
                
                # Format opening hours
                opening_hours = []
                if result.get('opening_hours', {}).get('weekday_text'):
                    opening_hours = result['opening_hours']['weekday_text']
                
                # Format reviews
                reviews = []
                if result.get('reviews'):
                    for review in result['reviews'][:3]:  # Top 3 reviews
                        reviews.append({
                            'author': review.get('author_name', 'Anonymous'),
                            'rating': review.get('rating', 0),
                            'text': review.get('text', '')[:200] + '...' if len(review.get('text', '')) > 200 else review.get('text', ''),
                            'time': review.get('relative_time_description', '')
                        })
                
                # Get photo reference for venue image
                photo_url = None
                if result.get('photos'):
                    photo_reference = result['photos'][0].get('photo_reference')
                    if photo_reference:
                        photo_url = f"https://maps.googleapis.com/maps/api/place/photo?maxwidth=400&photoreference={photo_reference}&key={self.api_key}"
                
                return {
                    'phone': result.get('formatted_phone_number', 'Phone not available'),
                    'website': result.get('website', 'Website not available'),
                    'opening_hours': opening_hours,
                    'reviews': reviews,
                    'total_reviews': result.get('user_ratings_total', 0),
                    'price_level': result.get('price_level', 'Price not available'),
                    'photo_url': photo_url,
                    'google_url': result.get('url', '')
                }
            
            return None
            
        except Exception as e:
            print(f"Error getting venue details: {str(e)}")
            return None
    
    def format_venue_suggestions(self, venues: List[Dict], city: str, event_type: str) -> str:
        """
        Format venue suggestions for display
        Args:
            venues: List of venue dictionaries
            city: City name
            event_type: Type of event
        Returns:
            Formatted string with venue suggestions
        """
        if not venues:
            return f"Sorry, I couldn't find any suitable venues for {event_type} in {city}. Please try a different location or event type."
        
        suggestions = f"Here are three venues in {city} suitable for your {event_type}:\n\n"
        
        for i, venue in enumerate(venues, 1):
            suggestions += f"{i}. **{venue['name']}**\n"
            suggestions += f"   📍 {venue['address']}\n"
            suggestions += f"   ⭐ Rating: {venue['rating']}"
            
            # Add total reviews count if available
            if venue.get('total_reviews', 0) > 0:
                suggestions += f" ({venue['total_reviews']} reviews)"
            suggestions += "\n"
            
            # Add price level if available
            if venue.get('price_level') and venue['price_level'] != 'Price not available':
                price_symbols = '💰' * int(venue['price_level']) if isinstance(venue['price_level'], (int, str)) and str(venue['price_level']).isdigit() else '💰'
                suggestions += f"   {price_symbols} Price Level: {venue['price_level']}\n"
            
            # Add phone if available
            if venue.get('phone') and venue['phone'] != 'Phone not available':
                suggestions += f"   📞 {venue['phone']}\n"
            
            # Add website if available
            if venue.get('website') and venue['website'] != 'Website not available':
                suggestions += f"   🌐 Website: {venue['website']}\n"
            
            # Add opening hours if available
            if venue.get('opening_hours') and len(venue['opening_hours']) > 0:
                suggestions += f"   🕒 Hours: {venue['opening_hours'][0]}\n"
            
            # Add recent review if available
            if venue.get('reviews') and len(venue['reviews']) > 0:
                review = venue['reviews'][0]
                suggestions += f"   💬 Recent Review: \"{review['text']}\" - {review['author']} ({review['rating']}⭐)\n"
            
            suggestions += "\n"
        
        return suggestions
