# Smart Pollution Navigation Map

**AI-Powered Route Navigation for Healthier Travel**

Navigate smarter, breathe cleaner. Get real-time routing suggestions that avoid highly polluted areas while considering your health profile.

## 🌍 Project Overview

The Smart Pollution Navigation Map is a comprehensive application that combines:
- **Real-time route optimization** with pollution awareness
- **Live air quality monitoring** with detailed pollutant tracking
- **Smart routing algorithms** that balance speed, distance, and air quality
- **Health-aware navigation** considering individual health conditions

### Problem Statement
Urban traffic is not just about congestion—it's about air quality. Commuters are often exposed to high pollution levels that aggravate respiratory conditions, asthma, and other health issues. Traditional navigation apps optimize only for speed or distance, ignoring air quality.

### Solution
PollutionNav helps drivers avoid high-pollution zones and choose healthier routes without significantly compromising travel time.

## 📋 Project Phases

### Phase 1: Maps & Navigation ✅ Ready
- Maps and navigation integration
- Source-destination routing
- Route drawing on map
- Distance & time calculation
- Pollution layer with live AQI
- Pollution heatmap
- Area-wise air quality
- Smart routing (3 types)

### Phase 2: Predictive Features
- AQI prediction (1hr, 2hr, 3hr)
- Historical weather integration
- Health profile routing
- User health preferences (asthma, elderly, cyclist, runner, child)

### Phase 3: Advanced Features
- AI risk scoring
- Health risk percentage
- Exposure scoring
- Smart notifications
- Analytics dashboard
- City pollution dashboard
- Weekly reports
- Safe travel time recommendations

## 🏗️ Architecture

```
smart_pollution_navigation_map/
├── backend/                 # Flask REST API
│   ├── app/
│   │   ├── routes/         # API endpoints
│   │   ├── services/       # Business logic
│   │   ├── models/         # Data models
│   │   ├── utils/          # Utilities
│   │   ├── ml/             # ML models
│   │   ├── config.py       # Configuration
│   │   └── database.py     # MongoDB
│   ├── requirements.txt
│   ├── run.py
│   └── README.md
│
├── frontend/                # React App
│   ├── src/
│   │   ├── components/     # React components
│   │   ├── pages/          # Pages
│   │   ├── services/       # API clients
│   │   ├── utils/          # Utilities
│   │   └── App.js
│   ├── package.json
│   ├── tailwind.config.js
│   └── README.md
│
└── README.md               # This file
```

## 🔧 Tech Stack

| Component | Technology | Version |
|-----------|-----------|---------|
| **Backend** | Flask | 2.3.2 |
| **Frontend** | React | 18.2.0 |
| **Database** | MongoDB | Latest |
| **Maps** | Google Maps API | Latest |
| **ML/AI** | TensorFlow | 2.13.0 |
| **Styling** | Tailwind CSS | 3.3.0 |

## 🚀 Quick Start

### Prerequisites
- Python 3.8+ with pip
- Node.js 16+ with npm
- MongoDB (local or Atlas)
- Google Maps API key

### Backend Setup

```bash
# Navigate to backend
cd backend

# Create virtual environment
python -m venv venv
source venv/Scripts/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env with your API keys and MongoDB URI

# Start server
python run.py
```

Server runs at: `http://localhost:5000`

### Frontend Setup

```bash
# Navigate to frontend
cd frontend

# Install dependencies
npm install

# Configure environment (optional)
# Create .env.local and add API URL

# Start development server
npm start
```

App runs at: `http://localhost:3000`

## 📚 API Endpoints

### Health Check
- `GET /api/health` - API status
- `GET /api/status` - Features list

### Maps & Navigation
- `POST /api/maps/directions` - Get directions
- `POST /api/maps/geocode` - Geocode address
- `POST /api/maps/reverse-geocode` - Reverse geocode
- `POST /api/maps/distance-matrix` - Distance matrix

### Smart Routing
- `POST /api/routing/fastest` - Fastest route
- `POST /api/routing/least-polluted` - Healthiest route
- `POST /api/routing/balanced` - Time-health balanced
- `POST /api/routing/all-options` - All options

### Pollution Data
- `POST /api/pollution/live-aqi` - Live AQI
- `POST /api/pollution/heatmap` - Heatmap data
- `POST /api/pollution/area-stats` - Area statistics
- `POST /api/pollution/history` - Historical data

## 💾 Database Schema

### pollution_data
Stores real-time AQI and pollutant measurements

```javascript
{
  location: { type: "Point", coordinates: [lng, lat] },
  aqi: Number,
  pm25: Number,
  pm10: Number,
  no2: Number,
  o3: Number,
  so2: Number,
  timestamp: Date
}
```

### routes
Stores user routes and preferences

```javascript
{
  user_id: String,
  source: { lat, lng, address },
  destination: { lat, lng, address },
  route_type: "fastest|least_polluted|balanced",
  distance: Number,
  duration: Number,
  pollution_level: Number,
  polyline: String,
  created_at: Date
}
```

## 🔑 Key Features

### 1. Three Smart Route Types
- **Fastest**: Traditional shortest time route
- **Least Polluted**: Minimizes air quality exposure
- **Balanced**: Optimizes between time and health

### 2. Real-time Air Quality
- Live AQI updates
- Multiple pollutant tracking (PM2.5, PM10, NO₂, O₃, SO₂)
- Color-coded severity indicators

### 3. Visual Analytics
- Pollution heatmaps
- Area-wise statistics
- Trend visualization
- Historical comparisons

### 4. Smart Notifications
- Route alerts
- Health warnings
- Safe time recommendations

## 📊 AQI Scale

| Level | Range | Status | Color |
|-------|-------|--------|-------|
| Good | 0-50 | Safe | 🟢 Green |
| Fair | 51-100 | Acceptable | 🟡 Yellow |
| Moderate | 101-150 | Unhealthy for sensitive groups | 🟠 Orange |
| Poor | 151-200 | Unhealthy | 🔴 Red |
| Very Poor | 201-300 | Very Unhealthy | 🟣 Purple |
| Severe | 300+ | Hazardous | ⬛ Dark Red |

## 🤖 ML Models (Phase 2+)

### AQI Prediction Model
- **Type**: LSTM Neural Network (TensorFlow)
- **Input**: Historical AQI, weather forecasts
- **Output**: AQI predictions for 1hr, 2hr, 3hr ahead
- **Training**: Historical weather + air quality data

### Health Risk Scorer
- **Type**: Logistic Regression
- **Factors**: Route pollution level, user health profile, travel duration
- **Output**: Health risk percentage

## 🔒 Environment Variables

Create `.env` files:

**Backend** (`backend/.env`):
```
MONGODB_URI=mongodb://localhost:27017/pollution_map
# Optional: current backend uses OpenStreetMap/Nominatim and OSRM for geocoding/routing
GOOGLE_MAPS_API_KEY=your_key
GOOGLE_PLACES_API_KEY=your_key
FLASK_ENV=development
FLASK_DEBUG=True
FLASK_PORT=5000
SECRET_KEY=your_secret_key
```

**Frontend** (`frontend/.env.local`):
```
REACT_APP_API_URL=http://localhost:5000/api
# Optional: current frontend does not strictly require a Google Maps API key
REACT_APP_GOOGLE_MAPS_API_KEY=your_key
```

## 📖 Getting Started

1. **Clone/Download** the project
2. **Follow Backend Setup** section
3. **Follow Frontend Setup** section
4. **Access** the app at `http://localhost:3000`

## 🧪 Testing

### Backend Tests
```bash
cd backend
python -m pytest
```

### Frontend Tests
```bash
cd frontend
npm test
```

## 🚢 Deployment

### Backend (Heroku/Railway)
```bash
cd backend
git push heroku main
```

### Frontend (Vercel/Netlify)
```bash
cd frontend
npm run build
# Deploy build/ folder
```

## 📝 API Request Examples

### Get Routes
```bash
curl -X POST http://localhost:5000/api/routing/all-options \
  -H "Content-Type: application/json" \
  -d '{
    "origin": {"lat": 28.6139, "lng": 77.2090},
    "destination": {"lat": 28.5355, "lng": 77.3910}
  }'
```

### Get AQI
```bash
curl -X POST http://localhost:5000/api/pollution/live-aqi \
  -H "Content-Type: application/json" \
  -d '{"lat": 28.6139, "lng": 77.2090}'
```

## 🤝 Contributing

1. Create a feature branch
2. Make your changes
3. Test thoroughly
4. Submit a pull request

## 📄 License

This project is open source and available under the MIT License.

## 📞 Support

For issues, questions, or suggestions:
- GitHub Issues
- Email: support@pollutionnav.com

## 🎯 Roadmap

- [x] Phase 1: Maps & Navigation
- [ ] Phase 2: Predictive Features & Health Profiles
- [ ] Phase 3: Advanced Analytics & Smart Notifications
- [ ] Mobile App (React Native)
- [ ] Global expansion with local AQI data sources
- [ ] Enterprise API for fleet management

## 🙏 Acknowledgments

- Google Maps API for mapping services
- TensorFlow for ML capabilities
- MongoDB for flexible data storage
- React & Flask communities

---

**Built with ❤️ for cleaner air and healthier commutes**
