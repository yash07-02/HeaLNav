# Smart Pollution Navigation Map - Backend

Flask REST API for smart pollution-aware route optimization.

## Architecture

```
backend/
├── app/
│   ├── routes/          # API endpoints
│   ├── services/        # Business logic
│   ├── models/          # Data models
│   ├── utils/           # Utility functions
│   ├── ml/              # ML models (Phase 2+)
│   ├── __init__.py      # Flask app factory
│   ├── config.py        # Configuration
│   └── database.py      # MongoDB connection
├── run.py               # Entry point
├── requirements.txt     # Dependencies
└── README.md            # This file
```

## Setup

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure Environment

Copy `.env.example` to `.env` and update:

```bash
cp .env.example .env
```

Edit `.env` with your:
- MongoDB connection string
- Google Maps API keys (optional; backend uses OpenStreetMap/Nominatim and OSRM by default)
- Flask configuration

### 3. MongoDB Setup

Ensure MongoDB is running:

```bash
# Windows
mongod

# Or use MongoDB Atlas (cloud)
```

### 4. Run Backend

```bash
python run.py
```

Server will start at `http://localhost:5000`

## API Endpoints

### Health Check
- `GET /api/health` - Health status
- `GET /api/status` - API status & features

### Maps & Navigation
- `POST /api/maps/directions` - Get directions
- `POST /api/maps/geocode` - Geocode address
- `POST /api/maps/reverse-geocode` - Reverse geocode
- `POST /api/maps/distance-matrix` - Distance matrix

### Smart Routing
- `POST /api/routing/fastest` - Fastest route
- `POST /api/routing/least-polluted` - Least polluted route
- `POST /api/routing/balanced` - Balanced route
- `POST /api/routing/all-options` - All route types

### Pollution Data
- `POST /api/pollution/live-aqi` - Live AQI
- `POST /api/pollution/heatmap` - AQI heatmap
- `POST /api/pollution/area-stats` - Area statistics
- `POST /api/pollution/history` - Historical data
- `POST /api/pollution/create` - Create pollution record (testing)

## Request/Response Examples

### Get Directions
```json
POST /api/maps/directions
{
  "origin": {"lat": 28.6139, "lng": 77.2090},
  "destination": {"lat": 28.5355, "lng": 77.3910}
}
```

### Get All Route Options
```json
POST /api/routing/all-options
{
  "origin": {"lat": 28.6139, "lng": 77.2090},
  "destination": {"lat": 28.5355, "lng": 77.3910}
}
```

### Get Live AQI
```json
POST /api/pollution/live-aqi
{
  "lat": 28.6139,
  "lng": 77.2090,
  "radius": 1000
}
```

## Database Schema

### pollution_data
```javascript
{
  "_id": ObjectId,
  "location": { "type": "Point", "coordinates": [lng, lat] },
  "aqi": Number,
  "pm25": Number,
  "pm10": Number,
  "no2": Number,
  "o3": Number,
  "so2": Number,
  "timestamp": Date,
  "created_at": Date
}
```

### routes
```javascript
{
  "_id": ObjectId,
  "user_id": String,
  "source": { "lat": Number, "lng": Number, "address": String },
  "destination": { "lat": Number, "lng": Number, "address": String },
  "route_type": String,
  "distance": Number,
  "duration": Number,
  "pollution_level": Number,
  "polyline": String,
  "created_at": Date,
  "updated_at": Date
}
```

## Features (Phase 1)

- ✅ Maps and navigation integration
- ✅ Source-destination routing
- ✅ Route drawing on map
- ✅ Distance/time calculation
- ✅ Live AQI data
- ✅ Pollution heatmap
- ✅ Area-wise air quality
- ✅ Smart routing (3 types)

## Upcoming Features

### Phase 2
- AQI prediction (1hr, 2hr, 3hr)
- Health profile routing
- User health preferences

### Phase 3
- AI risk scoring
- Smart notifications
- Analytics dashboard
- City pollution dashboard
- Weekly reports
