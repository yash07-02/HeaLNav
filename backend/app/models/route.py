"""Route models"""
from datetime import datetime
from bson.objectid import ObjectId

class Route:
    """Model for saved routes"""
    
    @staticmethod
    def create(user_id, source, destination, route_type='balanced', 
               distance=None, duration=None, pollution_level=None):
        """Create route document"""
        return {
            "_id": ObjectId(),
            "user_id": user_id,
            "source": {
                "lat": source['lat'],
                "lng": source['lng'],
                "address": source.get('address', '')
            },
            "destination": {
                "lat": destination['lat'],
                "lng": destination['lng'],
                "address": destination.get('address', '')
            },
            "route_type": route_type,  # 'fastest', 'least_polluted', 'balanced'
            "distance": distance,
            "duration": duration,
            "pollution_level": pollution_level,
            "polyline": None,  # Encoded polyline for route geometry
            "created_at": datetime.utcnow(),
            "updated_at": datetime.utcnow()
        }
