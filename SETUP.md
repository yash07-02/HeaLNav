# Development Setup Guide

## Prerequisites

### System Requirements
- Windows/Mac/Linux
- 4GB RAM minimum, 8GB recommended
- 2GB free disk space

### Required Software

1. **Python 3.8+**
   ```bash
   python --version
   ```

2. **Node.js 16+**
   ```bash
   node --version
   npm --version
   ```

3. **MongoDB**
   - **Option A**: Local installation
     - Download: https://www.mongodb.com/try/download/community
     - Start: `mongod`
   
   - **Option B**: MongoDB Atlas (Cloud)
     - Register: https://www.mongodb.com/cloud/atlas
     - Create cluster
     - Get connection string

4. **Git**
   ```bash
   git --version
   ```

## Step-by-Step Setup

### 1. Backend Setup

```bash
# Navigate to backend
cd backend

# Create Python virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Copy environment file
cp .env.example .env

# Edit .env file with your credentials
# - MONGODB_URI: Your MongoDB connection string
# - GOOGLE_MAPS_API_KEY: Your Google Maps API key (optional; OSM/Nominatim + OSRM are used by default)
# - GOOGLE_PLACES_API_KEY: Your Google Places API key (optional)
# - SECRET_KEY: A random secret key
```

### 2. MongoDB Setup

#### Option A: Local MongoDB

```bash
# Windows: Start MongoDB service
# Or run in terminal:
mongod

# Verify connection
mongo
# Should show MongoDB shell
```

#### Option B: MongoDB Atlas

1. Go to https://www.mongodb.com/cloud/atlas
2. Create free account
3. Create new cluster
4. Get connection string
5. Add to `.env`:
   ```
   MONGODB_URI=mongodb+srv://username:password@cluster.mongodb.net/pollution_map
   ```

### 3. Google Maps API Setup (Optional)

The current app uses OpenStreetMap/Nominatim for geocoding and OSRM for routing by default, so Google API keys are optional unless you add Google-specific features.

If you want to use Google services instead:
1. Go to https://console.cloud.google.com
2. Create new project
3. Enable APIs:
   - Maps JavaScript API
   - Directions API
   - Geocoding API
   - Distance Matrix API
   - Places API
4. Create API key
5. Add to `.env`:
   ```
   GOOGLE_MAPS_API_KEY=your_key_here
   GOOGLE_PLACES_API_KEY=your_key_here
   ```

### 4. Start Backend

```bash
cd backend

# Make sure virtual environment is activated
# Run Flask development server
python run.py

# Should output:
# Running on http://127.0.0.1:5000
```

### 5. Frontend Setup

In a new terminal:

```bash
# Navigate to frontend
cd frontend

# Install Node dependencies
npm install

# Start React development server
npm start

# Should open browser at http://localhost:3000
```

## Verification

### Backend Verification

```bash
# Test API health
curl http://localhost:5000/api/health

# Should return:
# {"status":"healthy","service":"Pollution Navigation Map API","version":"1.0.0"}
```

### Frontend Verification

- Open http://localhost:3000 in browser
- You should see the "Pollution Navigation Map" interface
- Navigation between Map and Dashboard pages should work

## Troubleshooting

### Port Already in Use

#### Flask (Port 5000)
```bash
# Find and kill process using port 5000
# Windows:
netstat -ano | findstr :5000
taskkill /PID <PID> /F

# Mac/Linux:
lsof -ti:5000 | xargs kill -9
```

#### React (Port 3000)
```bash
# Kill process and restart
# Mac/Linux:
lsof -ti:3000 | xargs kill -9
```

### MongoDB Connection Error

1. **Check MongoDB is running**
   ```bash
   # Windows - check service
   services.msc
   
   # Or test connection
   mongosh
   ```

2. **Check MONGODB_URI in .env**
   - Local: `mongodb://localhost:27017/pollution_map`
   - Atlas: `mongodb+srv://user:pass@cluster.mongodb.net/pollution_map`

3. **Firewall/Network**
   - Add MongoDB port to firewall whitelist
   - For Atlas: Whitelist your IP

### Google Maps API Key Issues

1. **Invalid key**
   - Verify in https://console.cloud.google.com
   - Check APIs are enabled

2. **Quota exceeded**
   - Check usage in Console
   - Upgrade plan if needed

3. **Incorrect key**
   - Copy key exactly from Console
   - No extra spaces

### Dependencies Installation Issues

```bash
# Backend - Clear cache and reinstall
pip cache purge
pip install -r requirements.txt --force-reinstall

# Frontend - Clear cache and reinstall
npm cache clean --force
npm install
```

## Development Workflow

### Making Changes

1. **Backend changes**
   ```bash
   cd backend
   # Edit files
   # Server auto-reloads with Flask debug mode
   ```

2. **Frontend changes**
   ```bash
   cd frontend
   # Edit files
   # Browser auto-refreshes
   ```

### Testing Endpoints

Use Postman or curl:

```bash
# Test geocoding
curl -X POST http://localhost:5000/api/maps/geocode \
  -H "Content-Type: application/json" \
  -d '{"address":"Times Square, New York"}'

# Test routing
curl -X POST http://localhost:5000/api/routing/all-options \
  -H "Content-Type: application/json" \
  -d '{
    "origin": {"lat": 40.7128, "lng": -74.0060},
    "destination": {"lat": 40.7489, "lng": -73.9680}
  }'
```

## Environment Variables Reference

### Backend (.env)

| Variable | Example | Description |
|----------|---------|-------------|
| MONGODB_URI | mongodb://localhost:27017/pollution_map | MongoDB connection |
| GOOGLE_MAPS_API_KEY | AIzaSyD... | Google Maps API key (optional) |
| GOOGLE_PLACES_API_KEY | AIzaSyD... | Google Places API key (optional) |
| FLASK_ENV | development | Flask environment |
| FLASK_DEBUG | True | Enable debug mode |
| FLASK_PORT | 5000 | Server port |
| SECRET_KEY | random-key | Session secret |

### Frontend (.env.local)

| Variable | Example | Description |
|----------|---------|-------------|
| REACT_APP_API_URL | http://localhost:5000/api | Backend API URL |
| REACT_APP_GOOGLE_MAPS_API_KEY | AIzaSyD... | Google Maps API key (optional) |

## Next Steps

1. ✅ Verify both servers are running
2. ✅ Test API endpoints
3. ✅ Explore the UI
4. ✅ Add sample pollution data
5. ✅ Test routing functionality
6. 📝 Continue with Phase 2 development

## Getting Help

- Check logs in terminal
- Review README files in backend/ and frontend/
- Check GitHub issues
- Contact the development team

---

**Ready to start developing?** Follow the steps above and you're good to go! 🚀
