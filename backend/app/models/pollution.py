"""Pollution data models"""
from datetime import datetime

class PollutionData:
    """Model for pollution data"""
    
    @staticmethod
    def create(location, aqi, pm25, pm10, no2, o3, so2, timestamp=None):
        """Create pollution data document"""
        return {
            "location": {
                "type": "Point",
                "coordinates": [location['lng'], location['lat']]
            },
            "aqi": aqi,
            "pm25": pm25,
            "pm10": pm10,
            "no2": no2,
            "o3": o3,
            "so2": so2,
            "timestamp": timestamp or datetime.utcnow(),
            "created_at": datetime.utcnow()
        }
    
    @staticmethod
    def create_bulk(locations_data):
        """Create multiple pollution data documents"""
        return [PollutionData.create(**data) for data in locations_data]

class AQIForecast:
    """Model for AQI forecast"""
    
    @staticmethod
    def create(location, aqi_1hr, aqi_2hr, aqi_3hr, timestamp=None):
        """Create AQI forecast document"""
        return {
            "location": {
                "type": "Point",
                "coordinates": [location['lng'], location['lat']]
            },
            "aqi_1hr": aqi_1hr,
            "aqi_2hr": aqi_2hr,
            "aqi_3hr": aqi_3hr,
            "timestamp": timestamp or datetime.utcnow(),
            "created_at": datetime.utcnow()
        }
