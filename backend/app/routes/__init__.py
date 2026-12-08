from flask import Blueprint

api_bp = Blueprint('api', __name__)

from app.routes import maps_routes
from app.routes import routing_routes
from app.routes import pollution_routes
from app.routes import health_routes
