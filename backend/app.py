from flask import Flask, jsonify
from flask_cors import CORS
import datetime

# Create Flask application
app = Flask("Abigail")

# Enable CORS for all routes (allows frontend to call backend)
CORS(app)

@app.route('/')
def home():
    """Home endpoint"""
    return jsonify({
        "message": "Welcome to the Backend API!",
        "service": "Flask Backend",
        "status": "running",
        "timestamp": datetime.datetime.now().isoformat()
    })

@app.route('/api/status')
def status():
    """Status endpoint"""
    return jsonify({
        "status": "healthy",
        "service": "backend-service",
        "version": "1.0.0",
        "timestamp": datetime.datetime.now().isoformat()
    })

@app.route('/api/message')
def get_message():
    """Message endpoint"""
    return jsonify({
        "message": "Hello from the Flask Backend!",
        "data": {
            "environment": "Docker Container",
            "port": 5000,
            "framework": "Flask"
        }
    })

if __name__ == '__main__':
    # Run the app on all interfaces (0.0.0.0) so it's accessible from outside the container
    app.run(host='0.0.0.0', port=5000, debug=True)