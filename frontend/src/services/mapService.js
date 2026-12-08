import axios from 'axios';

const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:5000/api';

const mapService = {
  // Get directions
  getDirections: async (origin, destination) => {
    try {
      const response = await axios.post(`${API_BASE_URL}/maps/directions`, {
        origin,
        destination,
      });
      return response.data;
    } catch (error) {
      console.error('Error getting directions:', error);
      throw error;
    }
  },

  // Geocode address
  geocode: async (address) => {
    try {
      const response = await axios.post(`${API_BASE_URL}/maps/geocode`, {
        address,
      });
      if (response.data.status === 'OK' && response.data.results.length > 0) {
        const location = response.data.results[0].geometry.location;
        return {
          lat: location.lat,
          lng: location.lng,
          address: response.data.results[0].formatted_address,
        };
      }
      throw new Error('No results found');
    } catch (error) {
      console.error('Geocoding error:', error);
      throw error;
    }
  },

  // Reverse geocode
  reverseGeocode: async (lat, lng) => {
    try {
      const response = await axios.post(`${API_BASE_URL}/maps/reverse-geocode`, {
        lat,
        lng,
      });
      return response.data;
    } catch (error) {
      console.error('Error reverse geocoding:', error);
      throw error;
    }
  },

  // Get all route options
  getAllRoutes: async (origin, destination) => {
    try {
      const response = await axios.post(`${API_BASE_URL}/routing/all-options`, {
        origin,
        destination,
      });
      return response.data;
    } catch (error) {
      console.error('Error getting routes:', error);
      throw error;
    }
  },
};

export default mapService;
