"""Health check routes"""
from flask import jsonify
from app.routes import api_bp

@api_bp.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'service': 'Pollution Navigation Map API',
        'version': '1.0.0'
    })

@api_bp.route('/status', methods=['GET'])
def status():
    """API status endpoint"""
    return jsonify({
        'status': 'operational',
        'phase': 'Phase 1 - Maps & Navigation',
        'features': [
            'Maps and navigation',
            'Pollution layer (Live AQI)',
            'Pollution heatmap',
            'Area wise air quality',
            'Smart routing (Fastest, Least Polluted, Balanced)'
        ]
    })
