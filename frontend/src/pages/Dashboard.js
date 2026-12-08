import React from 'react';
import { FiBarChart2, FiTrendingUp, FiClock } from 'react-icons/fi';

function Dashboard() {

  const aqs = [
    { name: 'Good', range: '0-50', color: 'bg-green-500' },
    { name: 'Fair', range: '51-100', color: 'bg-yellow-500' },
    { name: 'Moderate', range: '101-150', color: 'bg-orange-500' },
    { name: 'Poor', range: '151-200', color: 'bg-red-500' },
    { name: 'Very Poor', range: '201-300', color: 'bg-purple-500' },
    { name: 'Severe', range: '300+', color: 'bg-red-900' },
  ];

  const pollutants = [
    { name: 'PM2.5', value: 95, unit: 'µg/m³', normal: 35 },
    { name: 'PM10', value: 180, unit: 'µg/m³', normal: 100 },
    { name: 'NO₂', value: 65, unit: 'ppb', normal: 53 },
    { name: 'O₃', value: 48, unit: 'ppb', normal: 70 },
  ];

  return (
    <div className="min-h-screen bg-gray-50 p-8">
      <div className="max-w-7xl mx-auto">
        {/* Header */}
        <div className="mb-8">  
          <h1 className="text-4xl font-bold text-gray-900 mb-2">
            Air Quality Dashboard
          </h1>
          <p className="text-gray-600">
            Monitor pollution levels and plan healthier routes
          </p>
        </div>

        {/* Current Location Stats */}
        <div className="grid grid-cols-1 md:grid-cols-4 gap-6 mb-8">
          <div className="bg-white rounded-lg shadow p-6">
            <div className="flex items-center justify-between">
              <div>
                <p className="text-gray-600 text-sm font-medium">AQI</p>
                <p className="text-4xl font-bold text-orange-500">152</p>
              </div>
              <div className="bg-orange-100 p-4 rounded-full">
                <FiBarChart2 className="text-2xl text-orange-500" />
              </div>
            </div>
            <p className="text-red-500 text-sm mt-2">🔴 Unhealthy</p>
          </div>

          <div className="bg-white rounded-lg shadow p-6">
            <div className="flex items-center justify-between">
              <div>
                <p className="text-gray-600 text-sm font-medium">PM2.5</p>
                <p className="text-4xl font-bold text-red-500">95</p>
              </div>
              <div className="bg-red-100 p-4 rounded-full">
                <FiTrendingUp className="text-2xl text-red-500" />
              </div>
            </div>
            <p className="text-gray-600 text-sm mt-2">2.7x above normal</p>
          </div>

          <div className="bg-white rounded-lg shadow p-6">
            <div className="flex items-center justify-between">
              <div>
                <p className="text-gray-600 text-sm font-medium">PM10</p>
                <p className="text-4xl font-bold text-orange-500">180</p>
              </div>
              <div className="bg-orange-100 p-4 rounded-full">
                <FiTrendingUp className="text-2xl text-orange-500" />
              </div>
            </div>
            <p className="text-gray-600 text-sm mt-2">1.8x above normal</p>
          </div>

          <div className="bg-white rounded-lg shadow p-6">
            <div className="flex items-center justify-between">
              <div>
                <p className="text-gray-600 text-sm font-medium">Last Updated</p>
                <p className="text-2xl font-bold text-gray-900">5 mins ago</p>
              </div>
              <div className="bg-blue-100 p-4 rounded-full">
                <FiClock className="text-2xl text-blue-500" />
              </div>
            </div>
          </div>
        </div>

        {/* AQI Scale */}
        <div className="bg-white rounded-lg shadow p-6 mb-8">
          <h2 className="text-2xl font-bold text-gray-900 mb-4">AQI Scale</h2>
          <div className="grid grid-cols-2 md:grid-cols-6 gap-4">
            {aqs.map((aqi, index) => (
              <div key={index} className="text-center">
                <div className={`${aqi.color} h-16 rounded-lg mb-2`}></div>
                <p className="font-medium text-gray-900">{aqi.name}</p>
                <p className="text-sm text-gray-600">{aqi.range}</p>
              </div>
            ))}
          </div>
        </div>

        {/* Pollutants Details */}
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
          <div className="bg-white rounded-lg shadow p-6">
            <h2 className="text-2xl font-bold text-gray-900 mb-4">
              Major Pollutants
            </h2>
            <div className="space-y-4">
              {pollutants.map((pollutant, index) => (
                <div key={index} className="border-b pb-4">
                  <div className="flex justify-between items-start mb-2">
                    <p className="font-medium text-gray-900">{pollutant.name}</p>
                    <span className="bg-gray-100 px-3 py-1 rounded text-sm font-medium">
                      {pollutant.value} {pollutant.unit}
                    </span>
                  </div>
                  <div className="w-full bg-gray-200 rounded-full h-2">
                    <div
                      className="bg-red-500 h-2 rounded-full"
                      style={{
                        width: `${Math.min(
                          (pollutant.value / pollutant.normal) * 100,
                          100
                        )}%`,
                      }}
                    ></div>
                  </div>
                  <p className="text-xs text-gray-500 mt-1">
                    Normal: {pollutant.normal} {pollutant.unit}
                  </p>
                </div>
              ))}
            </div>
          </div>

          {/* Health Recommendations */}
          <div className="bg-white rounded-lg shadow p-6">
            <h2 className="text-2xl font-bold text-gray-900 mb-4">
              Health Recommendations
            </h2>
            <div className="space-y-3">
              <div className="bg-red-50 border-l-4 border-red-500 p-4 rounded">
                <p className="font-medium text-red-900">🚫 Avoid Outdoor Activities</p>
                <p className="text-sm text-red-700 mt-1">
                  Air quality is unhealthy. Minimize outdoor exposure.
                </p>
              </div>
              <div className="bg-orange-50 border-l-4 border-orange-500 p-4 rounded">
                <p className="font-medium text-orange-900">😷 Wear N95 Mask</p>
                <p className="text-sm text-orange-700 mt-1">
                  Use respiratory protection if going outside.
                </p>
              </div>
              <div className="bg-blue-50 border-l-4 border-blue-500 p-4 rounded">
                <p className="font-medium text-blue-900">🏠 Use Air Purifier</p>
                <p className="text-sm text-blue-700 mt-1">
                  Run HEPA air purifiers indoors to improve air quality.
                </p>
              </div>
              <div className="bg-green-50 border-l-4 border-green-500 p-4 rounded">
                <p className="font-medium text-green-900">✅ Use Healthier Routes</p>
                <p className="text-sm text-green-700 mt-1">
                  Check the map for low-pollution routes.
                </p>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}

export default Dashboard;


