#!/bin/bash

# Fields ML Project Setup Script
echo "Fields ML Project - Mobile Device Security Analysis"
echo "=================================================="

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed. Please install Python 3.8 or higher."
    exit 1
fi

# Check Python version
python_version=$(python3 -c "import sys; print(f'{sys.version_info.major}.{sys.version_info.minor}')")
echo "Python version: $python_version"

# Install dependencies
echo "Installing Python dependencies..."
pip3 install -r requirements.txt

# Create necessary directories
echo "Creating output directories..."
mkdir -p output/results
mkdir -p data

# Check if data file exists
if [ ! -f "data/synthetic_iphone_latest.csv" ]; then
    echo ""
    echo "⚠️  Data file not found!"
    echo "Please place your CSV data file in the 'data/' directory"
    echo "Expected file: data/synthetic_iphone_latest.csv"
    echo "Or update the file path in main.py"
    echo ""
fi

echo ""
echo "✅ Setup complete!"
echo ""
echo "To run the analysis:"
echo "  python3 main.py"
echo ""
echo "To install additional dependencies if needed:"
echo "  pip3 install pandas scikit-learn matplotlib"
echo ""
