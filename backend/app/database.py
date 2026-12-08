from pymongo import MongoClient
from pymongo.errors import ServerSelectionTimeoutError

client = None

def init_db(app):
    """Initialize MongoDB connection"""
    global client
    try:
        client = MongoClient(app.config['MONGODB_URI'], serverSelectionTimeoutMS=5000)
        client.admin.command('ping')
        print("✓ MongoDB connected successfully")
        
        # Create indexes
        db = client.get_database()
        
        # Routes collection indexes
        db.routes.create_index("user_id")
        db.routes.create_index("created_at")
        
        # Pollution data collection indexes
        db.pollution_data.create_index([("location", "2dsphere")])
        db.pollution_data.create_index("timestamp")
        
        # AQI history collection indexes
        db.aqi_history.create_index("timestamp")
        db.aqi_history.create_index([("location", "2dsphere")])
        
    except ServerSelectionTimeoutError as e:
        print(f"⚠ MongoDB not available: {e}")
        print("⚠ Running in demo mode without database")
        print("⚠ To use MongoDB, install it locally or set MONGODB_URI to MongoDB Atlas")
        client = None

def get_db():
    """Get database instance"""
    global client
    if client is None:
        print("⚠ Database not connected - returning None")
        return None
    return client.get_database()

def close_db():
    """Close database connection"""
    global client
    if client:
        client.close()
        print("MongoDB connection closed")
