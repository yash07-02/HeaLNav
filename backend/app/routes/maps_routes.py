"""Maps and navigation routes"""
from flask import request, jsonify
from app.routes import api_bp
from app.services.maps_service import MapsService

@api_bp.route('/maps/directions', methods=['POST'])
def get_directions():
    """Get directions between two points"""
    data = request.get_json()
    
    if not data or 'origin' not in data or 'destination' not in data:
        return jsonify({'error': 'Missing origin or destination'}), 400
    
    result = MapsService.get_directions(data['origin'], data['destination'])
    
    if result.get('status') != 'OK':
        return jsonify({'error': result.get('error_message', 'Failed to get directions')}), 400
    
    return jsonify(result)

@api_bp.route('/maps/geocode', methods=['POST'])
def geocode():
    """Geocode an address"""
    data = request.get_json()
    
    if not data or 'address' not in data:
        return jsonify({'error': 'Missing address'}), 400
    
    result = MapsService.geocode_address(data['address'])
    
    if result.get('status') != 'OK':
        return jsonify({'error': result.get('error_message', 'Geocoding failed')}), 400
    
    return jsonify(result)

@api_bp.route('/maps/reverse-geocode', methods=['POST'])
def reverse_geocode():
    """Reverse geocode coordinates"""
    data = request.get_json()
    
    if not data or 'lat' not in data or 'lng' not in data:
        return jsonify({'error': 'Missing latitude or longitude'}), 400
    
    result = MapsService.reverse_geocode(data['lat'], data['lng'])
    
    if result.get('status') != 'OK':
        return jsonify({'error': result.get('error_message', 'Reverse geocoding failed')}), 400
    
    return jsonify(result)

@api_bp.route('/maps/distance-matrix', methods=['POST'])
def distance_matrix():
    """Get distance matrix"""
    data = request.get_json()
    
    if not data or 'origins' not in data or 'destinations' not in data:
        return jsonify({'error': 'Missing origins or destinations'}), 400
    
    result = MapsService.get_distance_matrix(data['origins'], data['destinations'])
    
    if result.get('status') != 'OK':
        return jsonify({'error': result.get('error_message', 'Failed to get distance matrix')}), 400
    
    return jsonify(result)
