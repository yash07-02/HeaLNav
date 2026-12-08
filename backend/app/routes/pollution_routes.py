"""Pollution data routes"""
from flask import request, jsonify
from app.routes import api_bp
from app.services.pollution_service import PollutionService

@api_bp.route('/pollution/live-aqi', methods=['POST'])
def live_aqi():
    """Get live AQI for a location"""
    data = request.get_json()
    
    if not data or 'lat' not in data or 'lng' not in data:
        return jsonify({'error': 'Missing latitude or longitude'}), 400
    
    radius = data.get('radius', 1000)
    
    aqi_data = PollutionService.get_live_aqi(data['lat'], data['lng'], radius)
    
    if not aqi_data:
        return jsonify({'error': 'No pollution data available for this location'}), 404
    
    return jsonify(aqi_data)

@api_bp.route('/pollution/heatmap', methods=['POST'])
def aqi_heatmap():
    """Get AQI heatmap for a bounded area"""
    data = request.get_json()
    
    if not data or 'bounds' not in data:
        return jsonify({'error': 'Missing bounds'}), 400
    
    heatmap = PollutionService.get_aqi_heatmap(data['bounds'])
    
    return jsonify({'points': heatmap})

@api_bp.route('/pollution/area-stats', methods=['POST'])
def area_stats():
    """Get aggregated AQI statistics for an area"""
    data = request.get_json()
    
    if not data or 'bounds' not in data:
        return jsonify({'error': 'Missing bounds'}), 400
    
    stats = PollutionService.get_area_aqi_stats(data['bounds'])
    
    if not stats:
        return jsonify({'error': 'No pollution data available for this area'}), 404
    
    return jsonify(stats)

@api_bp.route('/pollution/history', methods=['POST'])
def aqi_history():
    """Get historical AQI data for a location"""
    data = request.get_json()
    
    if not data or 'lat' not in data or 'lng' not in data:
        return jsonify({'error': 'Missing latitude or longitude'}), 400
    
    hours = data.get('hours', 24)
    history = PollutionService.get_aqi_history(data['lat'], data['lng'], hours)
    
    return jsonify({'history': history})

@api_bp.route('/pollution/create', methods=['POST'])
def create_pollution_record():
    """Create a new pollution data record (for testing/demo)"""
    data = request.get_json()
    
    required_fields = ['location', 'aqi', 'pm25', 'pm10', 'no2', 'o3', 'so2']
    if not all(field in data for field in required_fields):
        return jsonify({'error': f'Missing required fields: {required_fields}'}), 400
    
    record_id = PollutionService.create_pollution_record(
        data['location'],
        data['aqi'],
        data['pm25'],
        data['pm10'],
        data['no2'],
        data['o3'],
        data['so2']
    )
    
    return jsonify({'id': record_id, 'message': 'Pollution record created'}), 201
