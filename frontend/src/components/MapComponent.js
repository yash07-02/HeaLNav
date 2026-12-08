import React, { useMemo, useState } from 'react';
import { MapContainer, TileLayer, Marker, Popup, Polyline, useMap } from 'react-leaflet';
import L from 'leaflet';
import markerIconUrl from 'leaflet/dist/images/marker-icon.png';
import markerShadowUrl from 'leaflet/dist/images/marker-shadow.png';
import 'leaflet/dist/leaflet.css';
import { FiMapPin, FiNavigation } from 'react-icons/fi';
import mapService from '../services/mapService';

const defaultCenter = {
  lat: 28.6139,
  lng: 77.2090,
};

const defaultZoom = 5;

const defaultIcon = L.icon({
  iconUrl: markerIconUrl,
  shadowUrl: markerShadowUrl,
  iconSize: [25, 41],
  iconAnchor: [12, 41],
  popupAnchor: [1, -34],
});

function ChangeView({ center, zoom }) {
  const map = useMap();
  map.setView(center, zoom);
  return null;
}

function decodePolyline(encoded) {
  const path = [];
  let index = 0;
  let lat = 0;
  let lng = 0;

  while (index < encoded.length) {
    let result = 0;
    let shift = 0;
    let byte = null;

    do {
      byte = encoded.charCodeAt(index++) - 63;
      result |= (byte & 0x1f) << shift;
      shift += 5;
    } while (byte >= 0x20);

    const deltaLat = (result & 1) ? ~(result >> 1) : (result >> 1);
    lat += deltaLat;

    result = 0;
    shift = 0;

    do {
      byte = encoded.charCodeAt(index++) - 63;
      result |= (byte & 0x1f) << shift;
      shift += 5;
    } while (byte >= 0x20);

    const deltaLng = (result & 1) ? ~(result >> 1) : (result >> 1);
    lng += deltaLng;

    path.push({ lat: lat / 1e5, lng: lng / 1e5 });
  }

  return path;
}

function MapComponent() {
  const [source, setSource] = useState('');
  const [destination, setDestination] = useState('');
  const [sourceCoords, setSourceCoords] = useState(null);
  const [destinationCoords, setDestinationCoords] = useState(null);
  const [routes, setRoutes] = useState(null);
  const [selectedRoute, setSelectedRoute] = useState('balanced');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const selectedRouteData = useMemo(() => {
    if (!routes || !selectedRoute) return null;
    return routes[selectedRoute] || null;
  }, [routes, selectedRoute]);

  const polylinePath = useMemo(() => {
    if (!selectedRouteData?.polyline) return [];
    return decodePolyline(selectedRouteData.polyline);
  }, [selectedRouteData]);

  const mapCenter = useMemo(() => {
    if (sourceCoords) return sourceCoords;
    if (destinationCoords) return destinationCoords;
    return defaultCenter;
  }, [sourceCoords, destinationCoords]);

  const mapZoom = useMemo(() => {
    if (sourceCoords || destinationCoords) return 11;
    return defaultZoom;
  }, [sourceCoords, destinationCoords]);

  const handleSourceChange = (e) => {
    setSource(e.target.value);
  };

  const handleDestinationChange = (e) => {
    setDestination(e.target.value);
  };

  const handleGeocodeSource = async () => {
    if (!source) return;
    setError(null);

    try {
      const coords = await mapService.geocode(source);
      setSourceCoords(coords);
    } catch (err) {
      setError('Unable to geocode source address.');
      console.error('Geocoding error:', err);
    }
  };

  const handleGeocodeDestination = async () => {
    if (!destination) return;
    setError(null);

    try {
      const coords = await mapService.geocode(destination);
      setDestinationCoords(coords);
    } catch (err) {
      setError('Unable to geocode destination address.');
      console.error('Geocoding error:', err);
    }
  };

  const handleGetRoutes = async () => {
    if (!sourceCoords || !destinationCoords) {
      setError('Please geocode both source and destination first.');
      return;
    }

    setLoading(true);
    setError(null);

    try {
      const allRoutes = await mapService.getAllRoutes(sourceCoords, destinationCoords);
      setRoutes(allRoutes);
      setSelectedRoute('balanced');
    } catch (err) {
      setError('Failed to get routes. Please try again.');
      console.error('Error getting routes:', err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="flex h-full gap-4 p-4 bg-gray-50">
      <div className="w-96 bg-white rounded-lg shadow-lg p-6 overflow-y-auto">
        <h2 className="text-2xl font-bold mb-6 text-gray-800">Route Planner</h2>

        {error && (
          <div className="mb-4 rounded-lg bg-red-50 border border-red-200 p-3 text-red-700">
            {error}
          </div>
        )}

        <div className="mb-4">
          <label className="block text-sm font-medium text-gray-700 mb-2">Source Location</label>
          <div className="flex gap-2">
            <input
              type="text"
              value={source}
              onChange={handleSourceChange}
              placeholder="Enter source address"
              className="flex-1 px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
            />
            <button
              onClick={handleGeocodeSource}
              className="bg-blue-500 text-white px-4 py-2 rounded-lg hover:bg-blue-600 flex items-center"
            >
              <FiMapPin />
            </button>
          </div>
          {sourceCoords && (
            <p className="text-xs text-green-600 mt-1">
              ✓ {sourceCoords.lat.toFixed(4)}, {sourceCoords.lng.toFixed(4)}
            </p>
          )}
        </div>

        <div className="mb-6">
          <label className="block text-sm font-medium text-gray-700 mb-2">Destination Location</label>
          <div className="flex gap-2">
            <input
              type="text"
              value={destination}
              onChange={handleDestinationChange}
              placeholder="Enter destination address"
              className="flex-1 px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
            />
            <button
              onClick={handleGeocodeDestination}
              className="bg-blue-500 text-white px-4 py-2 rounded-lg hover:bg-blue-600 flex items-center"
            >
              <FiMapPin />
            </button>
          </div>
          {destinationCoords && (
            <p className="text-xs text-green-600 mt-1">
              ✓ {destinationCoords.lat.toFixed(4)}, {destinationCoords.lng.toFixed(4)}
            </p>
          )}
        </div>

        <button
          onClick={handleGetRoutes}
          disabled={loading || !sourceCoords || !destinationCoords}
          className="w-full bg-green-500 text-white px-4 py-3 rounded-lg hover:bg-green-600 disabled:bg-gray-300 flex items-center justify-center gap-2 font-medium"
        >
          <FiNavigation />
          {loading ? 'Finding Routes...' : 'Find Routes'}
        </button>

        {routes && (
          <div className="mt-6">
            <h3 className="text-lg font-bold mb-4 text-gray-800">Available Routes</h3>

            {routes.fastest && (
              <div
                onClick={() => setSelectedRoute('fastest')}
                className={`route-card ${selectedRoute === 'fastest' ? 'active' : ''}`}
              >
                <div className="flex justify-between items-start">
                  <div>
                    <h4 className="font-bold text-gray-800">Fastest</h4>
                    <p className="text-sm text-gray-600">{(routes.fastest.distance / 1000).toFixed(1)} km</p>
                    <p className="text-sm text-gray-600">{Math.round(routes.fastest.duration / 60)} mins</p>
                  </div>
                  <span className="bg-blue-100 text-blue-700 px-3 py-1 rounded text-xs font-medium">Fastest</span>
                </div>
              </div>
            )}

            {routes.least_polluted && (
              <div
                onClick={() => setSelectedRoute('least_polluted')}
                className={`route-card ${selectedRoute === 'least_polluted' ? 'active' : ''}`}
              >
                <div className="flex justify-between items-start">
                  <div>
                    <h4 className="font-bold text-gray-800">Least Polluted</h4>
                    <p className="text-sm text-gray-600">{(routes.least_polluted.distance / 1000).toFixed(1)} km</p>
                    <p className="text-sm text-gray-600">{Math.round(routes.least_polluted.duration / 60)} mins</p>
                  </div>
                  <span className="bg-green-100 text-green-700 px-3 py-1 rounded text-xs font-medium">Healthy</span>
                </div>
              </div>
            )}

            {routes.balanced && (
              <div
                onClick={() => setSelectedRoute('balanced')}
                className={`route-card ${selectedRoute === 'balanced' ? 'active' : ''}`}
              >
                <div className="flex justify-between items-start">
                  <div>
                    <h4 className="font-bold text-gray-800">Balanced</h4>
                    <p className="text-sm text-gray-600">{(routes.balanced.distance / 1000).toFixed(1)} km</p>
                    <p className="text-sm text-gray-600">{Math.round(routes.balanced.duration / 60)} mins</p>
                  </div>
                  <span className="bg-yellow-100 text-yellow-700 px-3 py-1 rounded text-xs font-medium">Balanced</span>
                </div>
              </div>
            )}
          </div>
        )}
      </div>

      <div className="flex-1 bg-gray-200 rounded-lg overflow-hidden relative">
        <MapContainer center={mapCenter} zoom={mapZoom} scrollWheelZoom className="h-full w-full">
          <ChangeView center={mapCenter} zoom={mapZoom} />
          <TileLayer
            attribution='&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors'
            url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
          />
          {sourceCoords && (
            <Marker position={sourceCoords} icon={defaultIcon}>
              <Popup>Source</Popup>
            </Marker>
          )}
          {destinationCoords && (
            <Marker position={destinationCoords} icon={defaultIcon}>
              <Popup>Destination</Popup>
            </Marker>
          )}
          {polylinePath.length > 0 && (
            <Polyline pathOptions={{ color: '#2563eb', weight: 6, opacity: 0.8 }} positions={polylinePath} />
          )}
        </MapContainer>
      </div>
    </div>
  );
}

export default MapComponent;
