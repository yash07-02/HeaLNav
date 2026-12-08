import axios from 'axios';

const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:5000/api';

const pollutionService = {
  // Get live AQI
  getLiveAQI: async (lat, lng, radius = 1000) => {
    try {
      const response = await axios.post(`${API_BASE_URL}/pollution/live-aqi`, {
        lat,
        lng,
        radius,
      });
      return response.data;
    } catch (error) {
      console.error('Error getting live AQI:', error);
      throw error;
    }
  },

  // Get AQI heatmap
  getAQIHeatmap: async (bounds) => {
    try {
      const response = await axios.post(`${API_BASE_URL}/pollution/heatmap`, {
        bounds,
      });
      return response.data;
    } catch (error) {
      console.error('Error getting heatmap:', error);
      throw error;
    }
  },

  // Get area statistics
  getAreaStats: async (bounds) => {
    try {
      const response = await axios.post(`${API_BASE_URL}/pollution/area-stats`, {
        bounds,
      });
      return response.data;
    } catch (error) {
      console.error('Error getting area stats:', error);
      throw error;
    }
  },

  // Get history
  getHistory: async (lat, lng, hours = 24) => {
    try {
      const response = await axios.post(`${API_BASE_URL}/pollution/history`, {
        lat,
        lng,
        hours,
      });
      return response.data;
    } catch (error) {
      console.error('Error getting history:', error);
      throw error;
    }
  },
};

export default pollutionService;
