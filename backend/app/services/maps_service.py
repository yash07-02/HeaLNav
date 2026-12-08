"""Free-map integration service using OpenStreetMap and OSRM."""
import requests

class MapsService:
    """Service for OpenStreetMap geocoding and OSRM routing."""

    OSRM_BASE_URL = "http://router.project-osrm.org"
    NOMINATIM_URL = "https://nominatim.openstreetmap.org"
    HEADERS = {
        'User-Agent': 'smart-pollution-navigation-map/1.0',
        'Accept-Language': 'en'
    }

    @classmethod
    def _request(cls, url, params=None):
        try:
            response = requests.get(url, params=params, headers=cls.HEADERS, timeout=15)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            return {'status': 'ERROR', 'error_message': str(e)}

    @classmethod
    def get_directions(cls, origin, destination, mode='driving', alternatives=True):
        """Get directions using OSRM."""
        coords = f"{origin['lng']},{origin['lat']};{destination['lng']},{destination['lat']}"
        params = {
            'overview': 'full',
            'geometries': 'polyline',
            'steps': 'true',
            'annotations': 'true'
        }
        if alternatives:
            params['alternatives'] = 'true'

        url = f"{cls.OSRM_BASE_URL}/route/v1/driving/{coords}"
        result = cls._request(url, params=params)

        if result.get('code') != 'Ok':
            return {'status': 'ERROR', 'error_message': result.get('message', 'OSRM routing failed')}

        return {'status': 'OK', 'routes': result.get('routes', []), 'waypoints': result.get('waypoints', [])}

    @classmethod
    def get_distance_matrix(cls, origins, destinations):
        """Compute an approximate distance matrix with OSRM."""
        rows = []
        for origin in origins:
            row = []
            for destination in destinations:
                route_result = cls.get_directions(origin, destination, alternatives=False)
                if route_result.get('status') != 'OK' or not route_result.get('routes'):
                    row.append({'distance': None, 'duration': None})
                else:
                    route = route_result['routes'][0]
                    row.append({'distance': route.get('distance'), 'duration': route.get('duration')})
            rows.append(row)
        return {'status': 'OK', 'rows': rows}

    @classmethod
    def geocode_address(cls, address):
        """Convert address to coordinates using Nominatim."""
        params = {
            'format': 'json',
            'q': address,
            'limit': 1,
            'addressdetails': 1
        }
        data = cls._request(f"{cls.NOMINATIM_URL}/search", params=params)

        if not isinstance(data, list) or len(data) == 0:
            return {'status': 'ERROR', 'error_message': 'No geocoding results found'}

        item = data[0]
        return {
            'status': 'OK',
            'results': [
                {
                    'formatted_address': item.get('display_name'),
                    'geometry': {
                        'location': {
                            'lat': float(item['lat']),
                            'lng': float(item['lon'])
                        }
                    }
                }
            ]
        }

    @classmethod
    def reverse_geocode(cls, lat, lng):
        """Convert coordinates to address using Nominatim."""
        params = {
            'format': 'json',
            'lat': lat,
            'lon': lng,
            'addressdetails': 1
        }
        data = cls._request(f"{cls.NOMINATIM_URL}/reverse", params=params)

        if data.get('status') == 'ERROR':
            return data
        if data.get('error'):
            return {'status': 'ERROR', 'error_message': data.get('error')}

        return {
            'status': 'OK',
            'results': [
                {
                    'formatted_address': data.get('display_name'),
                    'geometry': {
                        'location': {
                            'lat': float(lat),
                            'lng': float(lng)
                        }
                    }
                }
            ]
        }
