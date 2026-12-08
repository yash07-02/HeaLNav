# Development Guide

## Getting Started for Developers

This guide covers development setup, architecture, coding standards, and contribution workflow.

## Quick Start (5 minutes)

### Windows
```bash
# Run setup
setup.bat

# Configure your .env files (backend/ and frontend/)

# Start servers
start.bat
```

### Mac/Linux
```bash
# Run setup
chmod +x setup.sh
./setup.sh

# Configure your .env files

# Start servers
chmod +x start.sh
./start.sh
```

## Project Architecture

### Three-Tier Architecture

```
┌─────────────────────────────────────┐
│        Frontend (React)              │ ← User Interface
│  - Maps & Route Planner             │
│  - Air Quality Dashboard            │
│  - Health Recommendations           │
└──────────────┬──────────────────────┘
               │ HTTP/JSON
               ↓
┌─────────────────────────────────────┐
│   Backend (Flask) - REST API        │ ← Business Logic
│  - Maps Service (Google)            │
│  - Routing Algorithms               │
│  - Pollution Data Processing        │
│  - ML Models (Future)               │
└──────────────┬──────────────────────┘
               │ Driver Protocol
               ↓
┌─────────────────────────────────────┐
│    Database (MongoDB)               │ ← Data Storage
│  - Pollution Records                │
│  - Routes                           │
│  - User Profiles (Future)           │
└─────────────────────────────────────┘
```

## Backend Development

### Adding a New API Endpoint

1. **Create a route function** in `app/routes/`
2. **Add business logic** in `app/services/`
3. **Define data model** in `app/models/` if needed
4. **Register route** in `app/routes/__init__.py`

#### Example: Add a new endpoint

```python
# In app/routes/new_feature_routes.py
from flask import request, jsonify
from app.routes import api_bp
from app.services.new_service import NewService

@api_bp.route('/feature/endpoint', methods=['POST'])
def new_endpoint():
    """New feature endpoint"""
    data = request.get_json()
    
    if not data or 'required_field' not in data:
        return jsonify({'error': 'Missing required_field'}), 400
    
    result = NewService.process_data(data)
    return jsonify(result)

# In app/routes/__init__.py
from app.routes import new_feature_routes
```

### Database Queries

#### Find documents
```python
from app.database import get_db

db = get_db()

# Find one
user = db.users.find_one({"_id": user_id})

# Find many
routes = db.routes.find({"user_id": user_id})

# Geospatial query
nearby = db.pollution_data.find({
    "location": {
        "$near": {
            "$geometry": {"type": "Point", "coordinates": [lng, lat]},
            "$maxDistance": 1000
        }
    }
})
```

#### Insert/Update
```python
# Insert one
result = db.collection.insert_one(document)

# Insert many
result = db.collection.insert_many([doc1, doc2])

# Update one
result = db.collection.update_one(
    {"_id": id},
    {"$set": {"field": new_value}}
)

# Replace
result = db.collection.replace_one(
    {"_id": id},
    new_document
)
```

### Testing Backend

```bash
cd backend

# Run all tests
python -m pytest

# Run specific test file
python -m pytest tests/test_routes.py

# Run with coverage
python -m pytest --cov=app tests/
```

### Debugging

```python
# Add debug output
print("Debug info:", variable)

# Use Flask logger
from flask import current_app
current_app.logger.info("Info message")
current_app.logger.error("Error message")

# Breakpoint (Python 3.7+)
breakpoint()  # or pdb.set_trace()
```

## Frontend Development

### Adding a New Component

1. **Create component file** in `src/components/`
2. **Use Tailwind CSS** for styling
3. **Call API services** for data
4. **Handle loading/error states**

#### Example: Create a new component

```javascript
// src/components/NewComponent.js
import React, { useState, useEffect } from 'react';
import apiService from '../services/apiService';

function NewComponent() {
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    const fetchData = async () => {
      try {
        const result = await apiService.getData();
        setData(result);
      } catch (err) {
        setError(err.message);
      } finally {
        setLoading(false);
      }
    };

    fetchData();
  }, []);

  if (loading) return <div>Loading...</div>;
  if (error) return <div>Error: {error}</div>;

  return (
    <div className="p-4 bg-white rounded-lg shadow">
      {/* Component content */}
    </div>
  );
}

export default NewComponent;
```

### API Service Calls

```javascript
// src/services/myService.js
import axios from 'axios';

const API_URL = process.env.REACT_APP_API_URL || 'http://localhost:5000/api';

const myService = {
  getData: async () => {
    try {
      const response = await axios.get(`${API_URL}/endpoint`);
      return response.data;
    } catch (error) {
      console.error('Error:', error);
      throw error;
    }
  },

  postData: async (payload) => {
    try {
      const response = await axios.post(`${API_URL}/endpoint`, payload);
      return response.data;
    } catch (error) {
      console.error('Error:', error);
      throw error;
    }
  }
};

export default myService;
```

### Styling with Tailwind

```javascript
// Use Tailwind classes
<div className="flex items-center justify-between p-4 bg-white rounded-lg shadow-md">
  <h1 className="text-2xl font-bold text-gray-900">Title</h1>
  <button className="bg-blue-500 text-white px-4 py-2 rounded hover:bg-blue-600">
    Click Me
  </button>
</div>

// Responsive design
<div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
  {/* Cards */}
</div>

// Colors
text-{color}-{shade}  // text-blue-500
bg-{color}-{shade}   // bg-green-100
border-{color}-{shade} // border-red-300
```

### Testing Frontend

```bash
cd frontend

# Run tests
npm test

# Run tests with coverage
npm test -- --coverage

# Build for production
npm run build
```

## Code Style & Standards

### Backend (Python)

```python
# Follow PEP 8
# Use type hints (Python 3.6+)
def process_route(route_data: dict) -> dict:
    """Process route data and return result."""
    pass

# Function naming: snake_case
def get_pollution_data():
    pass

# Class naming: PascalCase
class PollutionService:
    pass

# Constants: UPPER_SNAKE_CASE
MAX_ROUTE_DISTANCE = 100000

# Docstrings
def calculate_score(value: int) -> float:
    """Calculate score from value.
    
    Args:
        value: Input value
        
    Returns:
        float: Calculated score
    """
    return value * 0.5
```

### Frontend (JavaScript)

```javascript
// Follow ESLint rules
// Use arrow functions
const getData = async () => {
  return await fetchData();
};

// Function naming: camelCase
function processRoute(route) {
  return route;
}

// Component naming: PascalCase
function MapComponent() {
  return <div></div>;
}

// Constants: UPPER_SNAKE_CASE
const MAX_ZOOM_LEVEL = 20;

// JSDoc comments
/**
 * Calculate route score
 * @param {Object} route - Route object
 * @returns {number} Score
 */
const calculateScore = (route) => {
  return route.distance * 0.5;
};
```

## Common Tasks

### Adding a Database Index

```python
# In app/database.py init_db function
db.collection_name.create_index("field_name")
db.collection_name.create_index([("lat", "2dsphere")])  # Geospatial
db.collection_name.create_index([("field1", 1), ("field2", -1)])  # Compound
```

### Adding Environment Variables

1. **Add to `.env.example`**
```
NEW_VAR=default_value
```

2. **Access in code**
```python
# Backend
import os
value = os.getenv('NEW_VAR', 'default')

# Frontend
const value = process.env.REACT_APP_VAR_NAME;
```

### Adding Dependencies

**Backend:**
```bash
cd backend
source venv/bin/activate  # or venv\Scripts\activate on Windows
pip install new-package
pip freeze > requirements.txt
```

**Frontend:**
```bash
cd frontend
npm install new-package
```

### Running Backend in Debug Mode

```bash
cd backend
source venv/bin/activate

# With auto-reload
FLASK_ENV=development FLASK_DEBUG=True python run.py

# With debugger
python -m pdb run.py
```

## Git Workflow

### Branch Naming
```
feature/add-aqi-prediction     # New feature
bugfix/fix-routing-algorithm   # Bug fix
refactor/optimize-database     # Refactoring
docs/update-readme             # Documentation
```

### Commit Message Format
```
<type>: <subject>

<body>

<footer>
```

Examples:
```
feature: Add AQI prediction model

- Implement LSTM model with TensorFlow
- Add training pipeline
- Create prediction endpoint

Closes #42
```

## Common Issues & Solutions

### Port Already in Use
```bash
# Find and kill process
# Windows:
netstat -ano | findstr :5000
taskkill /PID <PID> /F

# Mac/Linux:
lsof -ti:5000 | xargs kill -9
```

### MongoDB Connection Error
```bash
# Check MongoDB is running
ps aux | grep mongod  # Mac/Linux
tasklist | findstr mongod  # Windows

# Test connection
mongosh mongodb://localhost:27017
```

### CORS Errors
- Check backend has `CORS()` enabled in `app/__init__.py`
- Verify frontend API URL is correct in `.env`

### React Module Not Found
```bash
cd frontend
rm -rf node_modules package-lock.json
npm install
```

### Python Module Not Found
```bash
cd backend
source venv/bin/activate
pip install -r requirements.txt
```

## Performance Optimization

### Backend
- Use database indexes for frequently queried fields
- Cache API responses with `functools.lru_cache`
- Use async operations for I/O-heavy tasks
- Profile with `cProfile` for bottlenecks

### Frontend
- Use React DevTools Profiler
- Code split with `React.lazy()`
- Memoize expensive computations
- Optimize images and assets

## Security Best Practices

1. **Never commit `.env` files**
2. **Validate all user inputs**
3. **Use HTTPS in production**
4. **Sanitize database queries**
5. **Keep dependencies updated**
6. **Use API rate limiting**
7. **Implement authentication (Phase 2)**

## Deployment Checklist

- [ ] All tests passing
- [ ] No console errors/warnings
- [ ] Environment variables configured
- [ ] Database migrations run
- [ ] Sensitive data in environment
- [ ] Analytics/logging configured
- [ ] Error handling in place
- [ ] Performance optimized

## Resources

### Documentation
- [Flask Documentation](https://flask.palletsprojects.com/)
- [React Documentation](https://react.dev/)
- [MongoDB Manual](https://docs.mongodb.com/manual/)
- [Tailwind CSS](https://tailwindcss.com/)
- [Google Maps API](https://developers.google.com/maps)

### Tools
- **API Testing**: [Postman](https://www.postman.com/)
- **Database GUI**: [MongoDB Compass](https://www.mongodb.com/products/compass)
- **Version Control**: Git
- **Code Editor**: VS Code with recommended extensions

## Getting Help

1. Check existing issues on GitHub
2. Review documentation files
3. Search error messages online
4. Ask team members
5. Post detailed questions with context

## Contributing

1. Fork the repository
2. Create feature branch
3. Make changes with tests
4. Follow code style
5. Submit pull request
6. Respond to review feedback

---

**Happy Coding!** 🚀
