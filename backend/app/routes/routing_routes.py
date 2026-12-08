"""Smart routing routes"""
from flask import request, jsonify
from app.routes import api_bp
from app.services.routing_service import RoutingService

@api_bp.route('/routing/fastest', methods=['POST'])
def fastest_route():
    """Get fastest route"""
    data = request.get_json()
    
    if not data or 'origin' not in data or 'destination' not in data:
        return jsonify({'error': 'Missing origin or destination'}), 400
    
    route = RoutingService.get_fastest_route(data['origin'], data['destination'])
    
    if not route:
        return jsonify({'error': 'Failed to calculate fastest route'}), 400
    
    return jsonify(route)

@api_bp.route('/routing/least-polluted', methods=['POST'])
def least_polluted_route():
    """Get least polluted route"""
    data = request.get_json()
    
    if not data or 'origin' not in data or 'destination' not in data:
        return jsonify({'error': 'Missing origin or destination'}), 400
    
    route = RoutingService.get_least_polluted_route(data['origin'], data['destination'])
    
    if not route:
        return jsonify({'error': 'Failed to calculate least polluted route'}), 400
    
    return jsonify(route)

@api_bp.route('/routing/balanced', methods=['POST'])
def balanced_route():
    """Get balanced route"""
    data = request.get_json()
    
    if not data or 'origin' not in data or 'destination' not in data:
        return jsonify({'error': 'Missing origin or destination'}), 400
    
    route = RoutingService.get_balanced_route(data['origin'], data['destination'])
    
    if not route:
        return jsonify({'error': 'Failed to calculate balanced route'}), 400
    
    return jsonify(route)

@api_bp.route('/routing/all-options', methods=['POST'])
def all_route_options():
    """Get all route options"""
    data = request.get_json()
    
    if not data or 'origin' not in data or 'destination' not in data:
        return jsonify({'error': 'Missing origin or destination'}), 400
    
    routes = RoutingService.get_all_route_options(data['origin'], data['destination'])
    
    return jsonify(routes)
