#!/usr/bin/env bash

# Smart Pollution Navigation Map - Start Servers
# Run this script to start both backend and frontend servers

echo "=========================================="
echo "Starting Smart Pollution Navigation Map"
echo "=========================================="
echo ""

# Check if backend/.env exists
if [ ! -f "backend/.env" ]; then
    echo "⚠ backend/.env not found. Creating from backend/.env.example"
    if [ -f "backend/.env.example" ]; then
        cp backend/.env.example backend/.env
        echo "⚠ Created backend/.env from backend/.env.example"
        echo "⚠ Edit backend/.env with your credentials before using sensitive services"
    else
        echo "⚠ backend/.env.example not found. Cannot create backend/.env"
        exit 1
    fi
fi

echo "Starting Backend Server..."
echo "Backend URL: http://localhost:5000"

# Start backend in background
cd backend

# Activate virtual environment
source venv/bin/activate

# Run Flask
python run.py &
BACKEND_PID=$!

cd ..

sleep 2

echo ""
echo "Starting Frontend Server..."
echo "Frontend URL: http://localhost:3000"
echo ""

# Ensure frontend/.env.local exists
if [ ! -f "frontend/.env.local" ]; then
    echo "⚠ frontend/.env.local not found. Creating default frontend/.env.local"
    cat > frontend/.env.local <<'EOF'
REACT_APP_API_URL=http://localhost:5000/api
REACT_APP_GOOGLE_MAPS_API_KEY=your_google_maps_api_key_here
EOF
    echo "⚠ Created frontend/.env.local. Edit it with your Google Maps API key if needed."
fi

# Start frontend
cd frontend
npm start &
FRONTEND_PID=$!

cd ..

echo ""
echo "=========================================="
echo "Both servers are starting..."
echo "=========================================="
echo ""
echo "Backend (Flask)   : http://localhost:5000"
echo "Frontend (React)  : http://localhost:3000"
echo ""
echo "Press Ctrl+C to stop both servers"
echo ""

# Wait for both processes
wait $BACKEND_PID $FRONTEND_PID
