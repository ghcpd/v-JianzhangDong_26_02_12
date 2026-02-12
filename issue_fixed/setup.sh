#!/bin/bash

# Setup script for Linux/Mac
# Creates virtual environment and installs dependencies

set -e

echo "Creating virtual environment..."
python3 -m venv .venv

echo "Activating virtual environment..."
source .venv/bin/activate

echo "Upgrading pip..."
pip install --upgrade pip setuptools wheel

echo "Installing dependencies from requirements.txt..."
pip install -r requirements.txt

echo "Creating logs directory..."
mkdir -p logs

echo "Setup complete!"
echo "To activate the environment: source .venv/bin/activate"
echo "To run tests: python auto_test.py"
