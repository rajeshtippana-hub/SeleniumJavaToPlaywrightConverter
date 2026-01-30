#!/bin/bash

# Port to run the application on
PORT=5001

echo "🚀 Starting B.L.A.S.T. Selenium to Playwright Converter..."

# Check if Ollama is running
if ! curl -s http://localhost:11434/api/tags | grep -q "codellama"; then
    echo "⚠️  Warning: 'codellama' model not found in Ollama."
    echo "Please run: ollama pull codellama"
fi

# Install dependencies if needed
echo "📦 Checking dependencies..."
pip3 install -r requirements.txt

# Start the Flask app
echo "🌐 App will be available at http://localhost:$PORT"
python3 app.py
