# Pollution Navigation Map - Frontend

React application for smart pollution-aware route navigation.

## Quick Start

### 1. Install Dependencies

```bash
npm install
```

### 2. Configure API

Update the API URL in `src/services/`:
- Edit `src/services/mapService.js` and `src/services/pollutionService.js` if needed
- Default: `http://localhost:5000/api`

### 3. Add Google Maps API Key (Optional)

In your `.env.local` file:
```
REACT_APP_GOOGLE_MAPS_API_KEY=your_api_key_here
```

The current app uses OpenStreetMap/Nominatim for geocoding and routing, so this key is optional unless you add Google-specific map features.

### 4. Start Development Server

```bash
npm start
```

Server will run at `http://localhost:3000`

## Project Structure

```
frontend/
├── src/
│   ├── components/       # React components
│   │   ├── Navigation.js
│   │   └── MapComponent.js
│   ├── pages/            # Page components
│   │   ├── MapPage.js
│   │   └── Dashboard.js
│   ├── services/         # API services
│   │   ├── mapService.js
│   │   └── pollutionService.js
│   ├── utils/            # Utility functions
│   ├── App.js            # Main app component
│   ├── index.js          # Entry point
│   └── index.css         # Tailwind styles
├── public/
│   └── index.html
├── package.json
├── tailwind.config.js
└── README.md
```

## Features (Phase 1)

### Map Page
- ✅ Source & destination input
- ✅ Address geocoding
- ✅ Route calculation
- ✅ Three route options (Fastest, Least Polluted, Balanced)
- ✅ Route comparison

### Dashboard
- ✅ Live AQI display
- ✅ Pollutant levels (PM2.5, PM10, NO₂, O₃)
- ✅ AQI scale reference
- ✅ Health recommendations
- ✅ Pollution trends

## Key Components

### MapComponent
Handles route planning with:
- Address geocoding
- Route calculation
- Route selection and comparison

### Dashboard
Shows:
- Current air quality
- Pollutant details
- Health recommendations
- AQI scale reference

## API Integration

The frontend connects to the Flask backend at `http://localhost:5000/api`:

- **Maps API**: Direction, geocoding, distance matrix
- **Routing API**: Fastest, least polluted, balanced routes
- **Pollution API**: Live AQI, heatmap, area stats, history

## Technologies Used

- **React 18** - UI framework
- **React Router** - Navigation
- **Axios** - HTTP client
- **Tailwind CSS** - Styling
- **Recharts** - Charts & visualization
- **React Icons** - Icon library

## Environment Variables

Create `.env.local`:
```
REACT_APP_API_URL=http://localhost:5000/api
# Optional: the app currently works with OpenStreetMap/Nominatim and OSRM
REACT_APP_GOOGLE_MAPS_API_KEY=your_key
```

## Build for Production

```bash
npm run build
```

Creates optimized production build in `build/` directory.

## Next Steps

- [ ] Integrate Google Maps embed
- [ ] Implement heatmap visualization
- [ ] Add real-time AQI data
- [ ] User authentication
- [ ] Route history & favorites
- [ ] Mobile responsive design
