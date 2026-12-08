module.exports = {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        aqi: {
          good: '#00E400',      // Green
          fair: '#FFFF00',      // Yellow
          moderate: '#FF7E00',  // Orange
          poor: '#FF0000',      // Red
          veryPoor: '#8F0000',  // Dark Red
          severe: '#4F0000',    // Very Dark Red
        }
      }
    },
  },
  plugins: [],
}
