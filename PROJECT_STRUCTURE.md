# Project Structure and File Organization

## Directory Tree

```
smart_pollution_navigation_map/
│
├── backend/                           # Flask REST API
│   ├── app/
│   │   ├── __init__.py               # Flask app factory
│   │   ├── config.py                 # Configuration classes
│   │   ├── database.py               # MongoDB connection
│   │   │
│   │   ├── routes/                   # API endpoint blueprints
│   │   │   ├── __init__.py
│   │   │   ├── maps_routes.py        # Maps and navigation endpoints
│   │   │   ├── routing_routes.py     # Smart routing endpoints
│   │   │   ├── pollution_routes.py   # Pollution data endpoints
│   │   │   └── health_routes.py      # Health check endpoints
│   │   │
│   │   ├── services/                 # Business logic
│   │   │   ├── __init__.py
│   │   │   ├── maps_service.py       # Google Maps integration
│   │   │   ├── routing_service.py    # Route optimization logic
│   │   │   └── pollution_service.py  # Pollution data management
│   │   │
│   │   ├── models/                   # Data models
│   │   │   ├── __init__.py
│   │   │   ├── pollution.py          # Pollution data models
│   │   │   └── route.py              # Route models
│   │   │
│   │   ├── utils/                    # Utility functions
│   │   │   ├── __init__.py
│   │   │   └── polyline.py           # Polyline encoding/decoding
│   │   │
│   │   └── ml/                       # Machine learning (Phase 2+)
│   │       ├── __init__.py
│   │       └── aqi_predictor.py      # AQI prediction model
│   │
│   ├── run.py                        # Application entry point
│   ├── requirements.txt              # Python dependencies
│   ├── .env.example                  # Environment variables template
│   └── README.md                     # Backend documentation
│
├── frontend/                         # React application
│   ├── src/
│   │   ├── components/               # React components
│   │   │   ├── Navigation.js         # Top navigation bar
│   │   │   └── MapComponent.js       # Map and route planner
│   │   │
│   │   ├── pages/                    # Page components
│   │   │   ├── MapPage.js            # Main map page
│   │   │   └── Dashboard.js          # Air quality dashboard
│   │   │
│   │   ├── services/                 # API client services
│   │   │   ├── mapService.js         # Maps API calls
│   │   │   └── pollutionService.js   # Pollution API calls
│   │   │
│   │   ├── utils/                    # Utility functions
│   │   │
│   │   ├── App.js                    # Main app component
│   │   ├── index.js                  # React entry point
│   │   └── index.css                 # Tailwind CSS styles
│   │
│   ├── public/
│   │   └── index.html                # HTML template
│   │
│   ├── package.json                  # NPM dependencies
│   ├── tailwind.config.js            # Tailwind CSS config
│   ├── postcss.config.js             # PostCSS config
│   ├── .env.local                    # Environment variables (local)
│   ├── .gitignore
│   └── README.md                     # Frontend documentation
│
├── README.md                         # Project documentation
├── SETUP.md                          # Setup and installation guide
├── API_DOCS.md                       # Complete API documentation
├── PROJECT_STRUCTURE.md              # This file
├── .gitignore                        # Git ignore rules
├── setup.sh / setup.bat              # Quick setup scripts
├── start.sh / start.bat              # Server startup scripts
├── load_sample_data.sh / .bat        # Sample data loader
└── LICENSE                           # Project license
```

## File Descriptions

### Backend Files

#### Core Files
- **`run.py`** - Entry point for Flask application
- **`app/__init__.py`** - Flask app factory, initializes all components
- **`app/config.py`** - Configuration classes (Dev, Prod, Test)
- **`app/database.py`** - MongoDB connection and initialization

#### Routes (API Endpoints)
- **`routes/maps_routes.py`** - Maps and geocoding endpoints
- **`routes/routing_routes.py`** - Smart routing algorithm endpoints
- **`routes/pollution_routes.py`** - Pollution data retrieval endpoints
- **`routes/health_routes.py`** - Health check and status endpoints

#### Services (Business Logic)
- **`services/maps_service.py`** - Google Maps API wrapper
- **`services/routing_service.py`** - Route optimization algorithms
- **`services/pollution_service.py`** - Pollution data processing

#### Data Models
- **`models/pollution.py`** - Pollution data and forecast models
- **`models/route.py`** - Route model definitions

#### Utilities
- **`utils/polyline.py`** - Google polyline encoding/decoding

#### ML Module
- **`ml/aqi_predictor.py`** - AQI prediction model (TensorFlow)

### Frontend Files

#### Components
- **`components/Navigation.js`** - Top navigation bar with links
- **`components/MapComponent.js`** - Main route planner UI

#### Pages
- **`pages/MapPage.js`** - Map and routing interface
- **`pages/Dashboard.js`** - Air quality dashboard and stats

#### Services
- **`services/mapService.js`** - API calls for maps and routing
- **`services/pollutionService.js`** - API calls for pollution data

#### Configuration
- **`tailwind.config.js`** - Tailwind CSS theme and settings
- **`postcss.config.js`** - PostCSS processor configuration
- **`package.json`** - NPM dependencies and scripts

### Root Documentation Files

- **`README.md`** - Main project overview and features
- **`SETUP.md`** - Detailed setup and installation instructions
- **`API_DOCS.md`** - Complete API endpoint documentation
- **`PROJECT_STRUCTURE.md`** - This file (directory organization)

### Helper Scripts

- **`setup.sh / setup.bat`** - Automated setup for both frontend and backend
- **`start.sh / start.bat`** - Start both servers simultaneously
- **`load_sample_data.sh / .bat`** - Load sample pollution data into MongoDB

## Data Flow

### Request Flow
```
User Input (React)
    ↓
MapComponent / Dashboard
    ↓
mapService / pollutionService
    ↓
API Endpoints (Flask)
    ↓
Routes (Business Logic)
    ↓
Services (Processing)
    ↓
Database (MongoDB)
    ↓
Response back to Frontend
```

### Key Data Entities

1. **Pollution Data**
   - Real-time AQI measurements
   - Pollutant levels (PM2.5, PM10, NO₂, O₃, SO₂)
   - Timestamps
   - Geographic coordinates

2. **Routes**
   - Source and destination
   - Distance and duration
   - Polyline for map display
   - Route type (fastest, least polluted, balanced)

3. **User Preferences** (Phase 2)
   - Health profile
   - Route preferences
   - Notification settings

## Technology Mapping

### Backend Technologies
- **Flask** - Web framework
- **PyMongo** - MongoDB driver
- **TensorFlow** - ML/AI
- **Requests** - HTTP client
- **Gunicorn** - WSGI server

### Frontend Technologies
- **React** - UI framework
- **React Router** - Navigation
- **Axios** - HTTP client
- **Tailwind CSS** - Styling
- **Google Maps API** - Maps embed
- **Recharts** - Data visualization

### Infrastructure
- **MongoDB** - NoSQL database
- **Google Maps API** - Maps and routing
- **Flask/Gunicorn** - Backend server
- **React/Webpack** - Frontend bundler

## Configuration Files

### Environment Configuration
- `backend/.env` - Backend configuration
- `frontend/.env.local` - Frontend configuration

### Build/Dependency Configuration
- `backend/requirements.txt` - Python packages
- `frontend/package.json` - NPM packages
- `frontend/tailwind.config.js` - CSS framework config
- `frontend/postcss.config.js` - CSS processor config

## API Endpoint Organization

### Maps & Navigation (/maps/*)
- `GET /health` - Health check
- `POST /directions` - Get directions
- `POST /geocode` - Address to coordinates
- `POST /reverse-geocode` - Coordinates to address
- `POST /distance-matrix` - Multiple distance calculations

### Smart Routing (/routing/*)
- `POST /fastest` - Fastest route
- `POST /least-polluted` - Healthiest route
- `POST /balanced` - Balanced route
- `POST /all-options` - All route types

### Pollution Data (/pollution/*)
- `POST /live-aqi` - Current AQI
- `POST /heatmap` - AQI heatmap data
- `POST /area-stats` - Area statistics
- `POST /history` - Historical AQI data
- `POST /create` - Create test data

## Database Collections

### MongoDB Collections
1. **pollution_data** - Real-time pollution measurements
2. **aqi_history** - Historical AQI records
3. **routes** - Saved user routes
4. **users** - User profiles (Phase 2)
5. **health_profiles** - Health preferences (Phase 2)

## File Size Reference

Typical file sizes:
- Backend: ~50 KB (code) + ~5 MB (dependencies)
- Frontend: ~80 KB (code) + ~600 MB (node_modules)
- Database: Variable (depends on data)

## Development vs Production

### Development
- Debug mode enabled
- Hot reload for both frontend and backend
- Verbose logging
- SQLite for testing (optional)

### Production
- Debug mode disabled
- Minified/bundled assets
- Error logging
- MongoDB Atlas (cloud)
- Deployed on Heroku/Railway/AWS

## Security Considerations

- API keys stored in `.env` (not in version control)
- CORS enabled for frontend
- Input validation on all endpoints
- Rate limiting (to be added)
- Authentication (Phase 2)

## Performance Optimization

### Backend
- MongoDB indexes on location and timestamp
- Polyline simplification for large routes
- Caching for frequently accessed data

### Frontend
- Code splitting by route
- Lazy loading of components
- Tailwind CSS purging
- Image optimization

---

This structure ensures:
- Clean separation of concerns
- Scalability for Phase 2 & 3 features
- Easy maintenance and testing
- Clear API organization
- Modular component design
