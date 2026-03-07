#!/bin/bash
# AQI Prediction Analysis Runner
# Code developed by: Moupriyo Jana
# Last updated: 2025

echo "=========================================="
echo "AQI Prediction Analysis"
echo "Code developed by: Moupriyo Jana"
echo "Last updated: 2025"
echo "=========================================="
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed"
    exit 1
fi

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Install requirements
echo "Installing requirements..."
pip install -r requirements.txt

# Run main analysis
echo ""
echo "Running AQI prediction analysis..."
python main.py

# Deactivate virtual environment
deactivate

echo ""
echo "=========================================="
echo "Analysis complete!"
echo "=========================================="
