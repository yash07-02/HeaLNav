#!/usr/bin/env bash

# Smart Pollution Navigation Map - Quick Start Script
# Run this script to set up and start the application

set -e

echo "=========================================="
echo "Smart Pollution Navigation Map"
echo "Quick Start Setup"
echo "=========================================="
echo ""

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Check prerequisites
echo "Checking prerequisites..."

# Check Python
if ! command -v python3 &> /dev/null; then
    echo -e "${RED}✗ Python 3 not found${NC}"
    echo "Please install Python 3.8+ from https://www.python.org"
    exit 1
fi
echo -e "${GREEN}✓ Python 3 found${NC}"

# Check Node.js
if ! command -v node &> /dev/null; then
    echo -e "${RED}✗ Node.js not found${NC}"
    echo "Please install Node.js 16+ from https://nodejs.org"
    exit 1
fi
echo -e "${GREEN}✓ Node.js found${NC}"

# Check MongoDB
if ! command -v mongod &> /dev/null && ! command -v mongosh &> /dev/null; then
    echo -e "${YELLOW}⚠ MongoDB not found${NC}"
    echo "If using MongoDB Atlas, that's okay. Otherwise install from https://www.mongodb.com/try/download/community"
else
    echo -e "${GREEN}✓ MongoDB found${NC}"
fi

echo ""
echo "=========================================="
echo "Setting up Backend..."
echo "=========================================="

cd backend

# Create virtual environment
if [ ! -d "venv" ]; then
    echo "Creating Python virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
source venv/bin/activate

# Install dependencies
echo "Installing Python dependencies..."
pip install -r requirements.txt

# Create .env file if doesn't exist
if [ ! -f ".env" ]; then
    echo "Creating .env file..."
    cp .env.example .env
    echo -e "${YELLOW}⚠ Edit backend/.env with your credentials${NC}"
    echo "  - MONGODB_URI"
    echo "  - GOOGLE_MAPS_API_KEY"
    echo "  - GOOGLE_PLACES_API_KEY"
fi

cd ..

echo ""
echo "=========================================="
echo "Setting up Frontend..."
echo "=========================================="

cd frontend

# Install dependencies
echo "Installing Node dependencies..."
npm install

# Create .env.local if doesn't exist
if [ ! -f ".env.local" ]; then
    echo "Creating .env.local file..."
    cat > .env.local << 'EOF'
REACT_APP_API_URL=http://localhost:5000/api
# Optional: use OpenStreetMap/Nominatim and OSRM by default
REACT_APP_GOOGLE_MAPS_API_KEY=your_key_here
EOF
    echo -e "${YELLOW}⚠ Edit frontend/.env.local with your Google Maps API key if needed${NC}"
fi

cd ..

echo ""
echo "=========================================="
echo "Setup Complete!"
echo "=========================================="
echo ""
echo -e "${GREEN}✓ Backend setup complete${NC}"
echo -e "${GREEN}✓ Frontend setup complete${NC}"
echo ""
echo "Next steps:"
echo "1. Configure credentials in backend/.env"
echo "2. Configure API key in frontend/.env.local"
echo "3. Start MongoDB (if using local)"
echo "4. Run './start.sh' to start both servers"
echo ""
echo "For detailed instructions, see SETUP.md"
