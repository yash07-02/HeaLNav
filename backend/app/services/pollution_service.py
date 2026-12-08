"""Pollution data service"""
from app.database import get_db
from datetime import datetime, timedelta

class PollutionService:
    """Service for pollution data management"""

    @staticmethod
    def get_live_aqi(lat, lng, radius=1000):
        """
        Get live AQI for a location
        Args:
            lat, lng: Location coordinates
            radius: Search radius in meters
        """
        db = get_db()
        if db is None:
            return None

        data = db.pollution_data.find_one({
            "location": {
                "$near": {
                    "$geometry": {
                        "type": "Point",
                        "coordinates": [lng, lat]
                    },
                    "$maxDistance": radius
                }
            }
        }, sort=[("timestamp", -1)])

        if data:
            data['_id'] = str(data['_id'])
            return data

        return None

    @staticmethod
    def get_aqi_heatmap(bounds, grid_size=50):
        """
        Get AQI heatmap data for a bounded area
        Args:
            bounds: {'ne': {'lat', 'lng'}, 'sw': {'lat', 'lng'}}
            grid_size: Grid cell size in pixels
        """
        db = get_db()
        if db is None:
            return []

        data = db.pollution_data.find({
            "location": {
                "$geoWithin": {
                    "$box": [
                        [bounds['sw']['lng'], bounds['sw']['lat']],
                        [bounds['ne']['lng'], bounds['ne']['lat']]
                    ]
                }
            }
        })

        heatmap_points = []
        for doc in data:
            coords = doc['location']['coordinates']
            heatmap_points.append({
                'location': {'lat': coords[1], 'lng': coords[0]},
                'aqi': doc.get('aqi', 50),
                'weight': doc.get('aqi', 50) / 500
            })

        return heatmap_points

    @staticmethod
    def get_area_aqi_stats(bounds):
        """Get aggregated AQI statistics for an area"""
        db = get_db()
        if db is None:
            return None

        pipeline = [
            {
                "$match": {
                    "location": {
                        "$geoWithin": {
                            "$box": [
                                [bounds['sw']['lng'], bounds['sw']['lat']],
                                [bounds['ne']['lng'], bounds['ne']['lat']]
                            ]
                        }
                    }
                }
            },
            {
                "$group": {
                    "_id": None,
                    "avg_aqi": {"$avg": "$aqi"},
                    "max_aqi": {"$max": "$aqi"},
                    "min_aqi": {"$min": "$aqi"},
                    "avg_pm25": {"$avg": "$pm25"},
                    "count": {"$sum": 1}
                }
            }
        ]

        result = list(db.pollution_data.aggregate(pipeline))
        return result[0] if result else None

    @staticmethod
    def get_aqi_history(lat, lng, hours=24):
        """Get historical AQI data for a location"""
        db = get_db()
        if db is None:
            return []

        since = datetime.utcnow() - timedelta(hours=hours)

        data = db.aqi_history.find({
            "location": {
                "$near": {
                    "$geometry": {
                        "type": "Point",
                        "coordinates": [lng, lat]
                    },
                    "$maxDistance": 1000
                }
            },
            "timestamp": {"$gte": since}
        }).sort("timestamp", 1)

        history = []
        for doc in data:
            doc['_id'] = str(doc['_id'])
            history.append(doc)

        return history

    @staticmethod
    def create_pollution_record(location, aqi, pm25, pm10, no2, o3, so2):
        """Create a new pollution data record"""
        db = get_db()
        if db is None:
            return None

        record = {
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
            "timestamp": datetime.utcnow(),
            "created_at": datetime.utcnow()
        }

        result = db.pollution_data.insert_one(record)
        return str(result.inserted_id)
