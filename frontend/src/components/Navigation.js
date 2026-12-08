import React from 'react';
import { Link } from 'react-router-dom';
import { FiMap, FiBarChart2, FiInfo } from 'react-icons/fi';

function Navigation() {
  return (
    <nav className="bg-white shadow-md">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex justify-between h-16">
          <div className="flex items-center">
            <Link to="/" className="flex items-center">
              <FiMap className="text-2xl text-blue-600 mr-3" />
              <span className="text-xl font-bold text-gray-800">
                PollutionNav
              </span>
            </Link>
          </div>
          
          <div className="flex items-center space-x-8">
            <Link 
              to="/" 
              className="text-gray-700 hover:text-blue-600 flex items-center"
            >
              <FiMap className="mr-2" />
              Map
            </Link>
            <Link 
              to="/dashboard" 
              className="text-gray-700 hover:text-blue-600 flex items-center"
            >
              <FiBarChart2 className="mr-2" />
              Dashboard
            </Link>
            <a 
              href="#about" 
              className="text-gray-700 hover:text-blue-600 flex items-center"
            >
              <FiInfo className="mr-2" />
              About
            </a>
          </div>
        </div>
      </div>
    </nav>
  );
}

export default Navigation;
