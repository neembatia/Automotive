#!/bin/bash

# Automotive Platform - Quick Setup Script

echo "🚗 Automotive Platform Setup"
echo "=============================="
echo ""

# Check Python version
echo "Checking Python version..."
python3 --version
echo ""

# Create virtual environment
echo "Creating virtual environment..."
python3 -m venv venv
echo "✓ Virtual environment created"
echo ""

# Activate virtual environment
echo "To activate the virtual environment, run:"
echo "  Linux/Mac: source venv/bin/activate"
echo "  Windows: venv\\Scripts\\activate"
echo ""

echo "After activating the virtual environment, run:"
echo "  pip install -r requirements.txt"
echo "  python manage.py makemigrations"
echo "  python manage.py migrate"
echo "  python manage.py createsuperuser"
echo "  python manage.py runserver"
echo ""

echo "Setup instructions completed!"
echo "Visit http://localhost:8000 after starting the server"
