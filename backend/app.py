import os
import sys
import random
from flask import Flask, render_template, request, jsonify
from datetime import datetime, timedelta

# Add the parent directory to the path for module discovery 
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Import the service (which contains the prediction logic)
import api_service

# --- Key Consolidation: Load the single shared API Key ---
MAP_API_KEY_ENV = os.environ.get('MAP_API_KEY', 'KEY_NOT_SET_IN_ENVIRONMENT')

# Initialize Flask App
template_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'templates'))
app = Flask(__name__, template_folder=template_dir)

# --- Mock Call Data for Heatmap ---
MERCED_COUNTY_BOUNDS = {
    "minLat": 37.25,
    "maxLat": 37.35,
    "minLng": -120.50,
    "maxLng": -120.43
}
CALL_TYPES = ["MEDICAL", "FIRE", "POLICE", "TRAFFIC"]

def generate_mock_calls(count=500):
    calls = []
    for _ in range(count):
        lat = random.uniform(MERCED_COUNTY_BOUNDS["minLat"], MERCED_COUNTY_BOUNDS["maxLat"])
        lng = random.uniform(MERCED_COUNTY_BOUNDS["minLng"], MERCED_COUNTY_BOUNDS["maxLng"])
        intensity = random.uniform(0.2, 1.0)
        calls.append({
            "lat": lat,
            "lng": lng,
            "type": random.choice(CALL_TYPES),
            "intensity": intensity,
            "timestamp": (datetime.now() - timedelta(days=random.randint(0,7))).isoformat()
        })
    return calls

# --- Routes ---

@app.route('/')
def index():
    """Main prediction interface."""
    return render_template('index.html', maps_js_api_key=MAP_API_KEY_ENV)

@app.route('/predict', methods=['POST'])
def predict():
    """Generate ambulance placement prediction."""
    try:
        data = request.json
        context_data = data.get('context_data', '') 
        prediction_query = data.get('prediction_query', '')
        
        if not prediction_query:
            return jsonify({"error": "Prediction query is required."}), 400

        result = generate_prediction(context_data, prediction_query)
        return jsonify({"prediction": result})

    except Exception as e:
        app.logger.error(f"Prediction error: {e}")
        return jsonify({"error": f"Unexpected server error: {str(e)}"}), 500

@app.route('/heatmap')
def heatmap():
    """Heatmap view (Leaflet) of emergency calls."""
    calls = generate_mock_calls(500)
    return render_template('heatmap.html', calls=calls, maps_js_api_key=MAP_API_KEY_ENV)

# --- Import generate_prediction ---
if __name__ == '__main__':
    try:
        from api_service import generate_prediction
    except ImportError:
        from backend.api_service import generate_prediction 

    app.run(debug=True)
