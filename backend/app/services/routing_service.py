"""Smart routing service"""
from app.services.maps_service import MapsService
from app.database import get_db
from app.utils.polyline import decode_polyline
import math

class RoutingService:
    """Service for smart route optimization and pollution-aware routing."""

    @staticmethod
    def calculate_pollution_score(pollution_levels):
        """Calculate pollution score for a route"""
        if not pollution_levels:
            return 50
        return sum(pollution_levels) / len(pollution_levels)

    @staticmethod
    def get_pollution_on_route(polyline_points, buffer_distance=500):
        """
        Get pollution data for points on the route
        Args:
            polyline_points: List of [lat, lng] coordinates
            buffer_distance: Search radius in meters
        """
        db = get_db()
        if db is None:
            return []

        pollution_data = []
        for point in polyline_points:
            nearby = db.pollution_data.find({
                "location": {
                    "$near": {
                        "$geometry": {
                            "type": "Point",
                            "coordinates": [point[1], point[0]]
                        },
                        "$maxDistance": buffer_distance
                    }
                }
            }).limit(1)

            for doc in nearby:
                pollution_data.append({
                    'aqi': doc.get('aqi', 50),
                    'pm25': doc.get('pm25'),
                    'location': point
                })

        return pollution_data

    @staticmethod
    def get_fastest_route(origin, destination):
        """Get fastest route from OSRM."""
        result = MapsService.get_directions(origin, destination, alternatives=True)
        if result.get('status') != 'OK':
            return None

        route = result.get('routes', [None])[0]
        if not route:
            return None

        return {
            'type': 'fastest',
            'distance': route.get('distance'),
            'duration': route.get('duration'),
            'polyline': route.get('geometry'),
            'steps': route.get('legs', [])[0].get('steps', []) if route.get('legs') else []
        }

    @staticmethod
    def get_least_polluted_route(origin, destination):
        """Get route with least pollution exposure."""
        result = MapsService.get_directions(origin, destination, alternatives=True)
        if result.get('status') != 'OK':
            return None

        best_route = None
        best_pollution_score = float('inf')

        for route in result.get('routes', []):
            polyline = route.get('geometry')
            path = decode_polyline(polyline)
            pollution_data = RoutingService.get_pollution_on_route(path)
            pollution_levels = [p['aqi'] for p in pollution_data]
            pollution_score = RoutingService.calculate_pollution_score(pollution_levels)

            route_data = {
                'type': 'least_polluted',
                'distance': route.get('distance'),
                'duration': route.get('duration'),
                'polyline': polyline,
                'steps': route.get('legs', [])[0].get('steps', []) if route.get('legs') else [],
                'pollution_score': pollution_score
            }

            if route_data['pollution_score'] < best_pollution_score:
                best_pollution_score = route_data['pollution_score']
                best_route = route_data

        return best_route

    @staticmethod
    def get_balanced_route(origin, destination):
        """Get balanced route (balance between speed and pollution)."""
        result = MapsService.get_directions(origin, destination, alternatives=True)
        if result.get('status') != 'OK':
            return None

        best_route = None
        best_score = float('inf')

        for route in result.get('routes', []):
            distance = route.get('distance')
            duration = route.get('duration')
            polyline = route.get('geometry')
            path = decode_polyline(polyline)
            pollution_data = RoutingService.get_pollution_on_route(path)
            pollution_levels = [p['aqi'] for p in pollution_data]
            pollution_score = RoutingService.calculate_pollution_score(pollution_levels)

            time_score = duration / 100
            balance_score = (time_score + pollution_score) / 2

            if balance_score < best_score:
                best_score = balance_score
                best_route = {
                    'type': 'balanced',
                    'distance': distance,
                    'duration': duration,
                    'polyline': polyline,
                    'steps': route.get('legs', [])[0].get('steps', []) if route.get('legs') else [],
                    'balance_score': balance_score,
                    'pollution_score': pollution_score
                }

        return best_route

    @staticmethod
    def get_all_route_options(origin, destination):
        """Get all three route types"""
        return {
            'fastest': RoutingService.get_fastest_route(origin, destination),
            'least_polluted': RoutingService.get_least_polluted_route(origin, destination),
            'balanced': RoutingService.get_balanced_route(origin, destination)
        }
