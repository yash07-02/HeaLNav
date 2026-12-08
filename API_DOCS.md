# API Documentation

## Base URL

```
http://localhost:5000/api
```

## Authentication

Currently no authentication required (Phase 1). Will be added in Phase 2.

## Response Format

All responses are JSON:

```json
{
  "status": "success|error",
  "data": { ... },
  "message": "Optional error message"
}
```

## Error Handling

HTTP Status Codes:
- `200` - Success
- `400` - Bad Request
- `401` - Unauthorized (Phase 2)
- `404` - Not Found
- `500` - Server Error

## Health & Status Endpoints

### Health Check

```
GET /health
```

Check API status.

**Response:**
```json
{
  "status": "healthy",
  "service": "Pollution Navigation Map API",
  "version": "1.0.0"
}
```

### API Status

```
GET /status
```

Get available features.

**Response:**
```json
{
  "status": "operational",
  "phase": "Phase 1 - Maps & Navigation",
  "features": [
    "Maps and navigation",
    "Pollution layer (Live AQI)",
    "Pollution heatmap",
    "Area wise air quality",
    "Smart routing (Fastest, Least Polluted, Balanced)"
  ]
}
```

## Maps & Navigation Endpoints

### Get Directions

```
POST /maps/directions
```

Get route directions between two points.

**Request:**
```json
{
  "origin": {
    "lat": 28.6139,
    "lng": 77.2090
  },
  "destination": {
    "lat": 28.5355,
    "lng": 77.3910
  }
}
```

**Response:**
```json
{
  "status": "OK",
  "routes": [
    {
      "summary": "MG Road",
      "legs": [
        {
          "distance": {"text": "15.2 km", "value": 15200},
          "duration": {"text": "28 mins", "value": 1680},
          "steps": [...]
        }
      ],
      "overview_polyline": {
        "points": "encoded_polyline_string"
      }
    }
  ]
}
```

### Geocode Address

```
POST /maps/geocode
```

Convert address to coordinates.

**Request:**
```json
{
  "address": "Times Square, New York"
}
```

**Response:**
```json
{
  "status": "OK",
  "results": [
    {
      "formatted_address": "Times Square, Manhattan, NY 10036, USA",
      "geometry": {
        "location": {
          "lat": 40.758896,
          "lng": -73.985130
        },
        "location_type": "ROOFTOP"
      },
      "address_components": [...]
    }
  ]
}
```

### Reverse Geocode

```
POST /maps/reverse-geocode
```

Convert coordinates to address.

**Request:**
```json
{
  "lat": 40.758896,
  "lng": -73.985130
}
```

**Response:**
```json
{
  "status": "OK",
  "results": [
    {
      "formatted_address": "Times Square, Manhattan, NY 10036, USA",
      "address_components": [...]
    }
  ]
}
```

### Distance Matrix

```
POST /maps/distance-matrix
```

Get distance and time between multiple origins and destinations.

**Request:**
```json
{
  "origins": [
    {"lat": 28.6139, "lng": 77.2090},
    {"lat": 28.5892, "lng": 77.1984}
  ],
  "destinations": [
    {"lat": 28.5355, "lng": 77.3910},
    {"lat": 28.5244, "lng": 77.1855}
  ]
}
```

**Response:**
```json
{
  "status": "OK",
  "rows": [
    {
      "elements": [
        {
          "distance": {"text": "15.2 km", "value": 15200},
          "duration": {"text": "28 mins", "value": 1680},
          "status": "OK"
        }
      ]
    }
  ]
}
```

## Smart Routing Endpoints

### Get Fastest Route

```
POST /routing/fastest
```

Get the fastest route based on time.

**Request:**
```json
{
  "origin": {"lat": 28.6139, "lng": 77.2090},
  "destination": {"lat": 28.5355, "lng": 77.3910}
}
```

**Response:**
```json
{
  "type": "fastest",
  "distance": 15200,
  "duration": 1680,
  "polyline": "encoded_polyline_string",
  "steps": [...]
}
```

### Get Least Polluted Route

```
POST /routing/least-polluted
```

Get route with lowest pollution exposure.

**Request:**
```json
{
  "origin": {"lat": 28.6139, "lng": 77.2090},
  "destination": {"lat": 28.5355, "lng": 77.3910}
}
```

**Response:**
```json
{
  "type": "least_polluted",
  "distance": 16500,
  "duration": 1920,
  "polyline": "encoded_polyline_string",
  "pollution_score": 45,
  "steps": [...]
}
```

### Get Balanced Route

```
POST /routing/balanced
```

Get route balancing time and pollution (50% each).

**Request:**
```json
{
  "origin": {"lat": 28.6139, "lng": 77.2090},
  "destination": {"lat": 28.5355, "lng": 77.3910}
}
```

**Response:**
```json
{
  "type": "balanced",
  "distance": 15800,
  "duration": 1800,
  "polyline": "encoded_polyline_string",
  "balance_score": 48,
  "steps": [...]
}
```

### Get All Route Options

```
POST /routing/all-options
```

Get all three route types at once.

**Request:**
```json
{
  "origin": {"lat": 28.6139, "lng": 77.2090},
  "destination": {"lat": 28.5355, "lng": 77.3910}
}
```

**Response:**
```json
{
  "fastest": {...},
  "least_polluted": {...},
  "balanced": {...}
}
```

## Pollution Data Endpoints

### Get Live AQI

```
POST /pollution/live-aqi
```

Get current AQI and pollutants for a location.

**Request:**
```json
{
  "lat": 28.6139,
  "lng": 77.2090,
  "radius": 1000
}
```

**Response:**
```json
{
  "_id": "objectid",
  "location": {
    "type": "Point",
    "coordinates": [77.2090, 28.6139]
  },
  "aqi": 152,
  "pm25": 95,
  "pm10": 180,
  "no2": 65,
  "o3": 48,
  "so2": 25,
  "timestamp": "2024-05-26T10:30:00Z",
  "created_at": "2024-05-26T10:30:00Z"
}
```

### Get AQI Heatmap

```
POST /pollution/heatmap
```

Get heatmap data for a bounded area.

**Request:**
```json
{
  "bounds": {
    "ne": {"lat": 28.7041, "lng": 77.3210},
    "sw": {"lat": 28.4089, "lng": 77.0690}
  }
}
```

**Response:**
```json
{
  "points": [
    {
      "location": {"lat": 28.6139, "lng": 77.2090},
      "aqi": 152,
      "weight": 0.304
    },
    {
      "location": {"lat": 28.5892, "lng": 77.1984},
      "aqi": 98,
      "weight": 0.196
    }
  ]
}
```

### Get Area Statistics

```
POST /pollution/area-stats
```

Get aggregated statistics for an area.

**Request:**
```json
{
  "bounds": {
    "ne": {"lat": 28.7041, "lng": 77.3210},
    "sw": {"lat": 28.4089, "lng": 77.0690}
  }
}
```

**Response:**
```json
{
  "avg_aqi": 125,
  "max_aqi": 180,
  "min_aqi": 65,
  "avg_pm25": 78,
  "count": 24
}
```

### Get AQI History

```
POST /pollution/history
```

Get historical AQI data for a location.

**Request:**
```json
{
  "lat": 28.6139,
  "lng": 77.2090,
  "hours": 24
}
```

**Response:**
```json
{
  "history": [
    {
      "_id": "objectid",
      "aqi": 145,
      "pm25": 88,
      "timestamp": "2024-05-25T10:30:00Z"
    },
    {
      "_id": "objectid",
      "aqi": 152,
      "pm25": 95,
      "timestamp": "2024-05-26T10:30:00Z"
    }
  ]
}
```

### Create Pollution Record (Testing)

```
POST /pollution/create
```

Create a new pollution data record (for testing/demo).

**Request:**
```json
{
  "location": {"lat": 28.6139, "lng": 77.2090},
  "aqi": 152,
  "pm25": 95,
  "pm10": 180,
  "no2": 65,
  "o3": 48,
  "so2": 25
}
```

**Response:**
```json
{
  "id": "objectid",
  "message": "Pollution record created"
}
```

## Query Parameters

### Pagination (Future)
- `skip`: Number of records to skip
- `limit`: Number of records to return
- `sort`: Field to sort by

### Filtering (Future)
- `aqi_min`: Minimum AQI
- `aqi_max`: Maximum AQI
- `date_from`: Start date
- `date_to`: End date

## Rate Limiting

- No rate limiting in Phase 1
- Will be implemented in Phase 2
- Expected: 100 requests/minute

## CORS

All endpoints support CORS for frontend integration.

## Example cURL Requests

### Geocode Address
```bash
curl -X POST http://localhost:5000/api/maps/geocode \
  -H "Content-Type: application/json" \
  -d '{
    "address": "Taj Mahal, Agra, India"
  }'
```

### Get All Routes
```bash
curl -X POST http://localhost:5000/api/routing/all-options \
  -H "Content-Type: application/json" \
  -d '{
    "origin": {"lat": 28.6139, "lng": 77.2090},
    "destination": {"lat": 28.5355, "lng": 77.3910}
  }'
```

### Get Live AQI
```bash
curl -X POST http://localhost:5000/api/pollution/live-aqi \
  -H "Content-Type: application/json" \
  -d '{
    "lat": 28.6139,
    "lng": 77.2090,
    "radius": 1000
  }'
```

### Create Test Data
```bash
curl -X POST http://localhost:5000/api/pollution/create \
  -H "Content-Type: application/json" \
  -d '{
    "location": {"lat": 28.6139, "lng": 77.2090},
    "aqi": 152,
    "pm25": 95,
    "pm10": 180,
    "no2": 65,
    "o3": 48,
    "so2": 25
  }'
```

## HTTP Status Codes Reference

| Code | Meaning | Example |
|------|---------|---------|
| 200 | OK | Successful request |
| 201 | Created | Pollution record created |
| 400 | Bad Request | Missing required fields |
| 404 | Not Found | No data available |
| 500 | Server Error | Internal error |

## Changelog

### Version 1.0.0 (Phase 1)
- Initial API release
- Maps & Navigation endpoints
- Smart Routing endpoints
- Pollution Data endpoints
- Health check endpoints

### Upcoming (Phase 2)
- User authentication
- AQI prediction endpoints
- Health profile endpoints
- Rate limiting
- Advanced filtering

---

**Need help?** See SETUP.md or README.md
