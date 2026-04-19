#!/bin/bash
# Jobbie Python Backend Setup Script
# For Linux/macOS

set -e

echo "============================================================"
echo "Jobbie Python Backend Setup"
echo "============================================================"

# Check Python version
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed"
    exit 1
fi

PYTHON_VERSION=$(python3 -c 'import sys; print(".".join(map(str, sys.version_info[:2])))')
echo "✓ Python $PYTHON_VERSION found"

# Create virtual environment
if [ ! -d "venv" ]; then
    echo ""
    echo "Creating virtual environment..."
    python3 -m venv venv
    echo "✓ Virtual environment created"
else
    echo "✓ Virtual environment already exists"
fi

# Activate virtual environment
echo ""
echo "Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "Installing dependencies..."
pip install -r requirements.txt > /dev/null
echo "✓ Dependencies installed"

# Check for .env file
if [ ! -f ".env" ]; then
    echo ""
    echo "⚠️  .env file not found!"
    echo "Creating .env from .env.example..."
    cp .env.example .env
    echo ""
    echo "✓ .env file created from template"
    echo ""
    echo "⚠️  IMPORTANT: Update .env with your values:"
    echo "  - DATABASE_URL: Your Supabase PostgreSQL connection string"
    echo "  - JWT_SECRET_KEY: A secure random string (min 32 characters)"
    echo ""
    echo "Once updated, run this script again to start the server."
    exit 0
fi

# Validate .env
echo ""
echo "Validating .env configuration..."
if ! grep -q "DATABASE_URL" .env; then
    echo "❌ DATABASE_URL not set in .env"
    exit 1
fi
echo "✓ DATABASE_URL configured"

if ! grep -q "JWT_SECRET_KEY.*." .env; then
    echo "❌ JWT_SECRET_KEY not set in .env"
    exit 1
fi
echo "✓ JWT_SECRET_KEY configured"

# Start development server
echo ""
echo "============================================================"
echo "Starting FastAPI Development Server"
echo "============================================================"
echo "API Documentation: http://localhost:8000/docs"
echo "Health Check: http://localhost:8000/health"
echo "Press Ctrl+C to stop the server"
echo "============================================================"
echo ""

python -m uvicorn app.main:app --reload
