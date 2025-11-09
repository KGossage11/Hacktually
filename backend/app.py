import os
import sys
import random
from flask import Flask, render_template, request, jsonify, send_from_directory
from datetime import datetime, timedelta
from dotenv import load_dotenv

load_dotenv()
print("[DEBUG] Startup environment check:")
for k, v in os.environ.items():
    if "GEMINI" in k.upper():
        print(f"   {k} = {v[:6]}..." if v else f"   {k} = (empty)")

if not os.environ.get("GEMINI_API_KEY"):
    print("[ERROR] GEMINI_API_KEY not visible at app startup!")
else:
    print("[DEBUG] GEMINI_API_KEY detected.")

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import api_service

MAP_API_KEY_ENV = os.environ.get('MAP_API_KEY', 'KEY_NOT_SET_IN_ENVIRONMENT')

template_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'templates'))
app = Flask(__name__, template_folder=template_dir)

# Point to React build folder
REACT_BUILD_DIR = os.path.join(os.path.dirname(__file__), 'merced-county-emergency-call-heatmap-test', 'dist')

# --- Mock Call Generation (matching your React heatmap logic) ---
MERCED_COUNTY_CENTER = [37.306969, -120.481972]
SIGMA_DEVIATION = 0.008

# Daytime hotspots (5am - 7pm)
HOTSPOTS = [
    {"name": "Downtown West", "lat": 37.3086, "lng": -120.4923, "weight": 0.18, "highPriorityBias": 0.30},
    {"name": "Downtown East", "lat": 37.3025, "lng": -120.4655, "weight": 0.18, "highPriorityBias": 0.30},
    {"name": "Central Merced", "lat": 37.3202, "lng": -120.4748, "weight": 0.14, "highPriorityBias": 0.30},
    {"name": "North Neighborhood", "lat": 37.3512, "lng": -120.4769, "weight": 0.1, "highPriorityBias": 0.50},
    {"name": "West Neighborhood", "lat": 37.3339, "lng": -120.4897, "weight": 0.1, "highPriorityBias": 0.50},
    {"name": "East Neighborhood", "lat": 37.3225, "lng": -120.4551, "weight": 0.10, "highPriorityBias": 0.50},
    {"name": "Southwest Neighborhood", "lat": 37.2947, "lng": -120.4981, "weight": 0.08, "highPriorityBias": 0.50},
    {"name": "Southeast Neighborhood", "lat": 37.2863, "lng": -120.4428, "weight": 0.1, "highPriorityBias": 0.50},
    {"name": "Way north", "lat": 37.3725, "lng": -120.4549, "weight": 0.02, "highPriorityBias": 0.50},
]

# Nighttime hotspots (7pm - 5am)
HOTSPOTS_NIGHT = [
    {"name": "Downtown West", "lat": 37.3086, "lng": -120.4923, "weight": 0.05, "highPriorityBias": 0.30},
    {"name": "Downtown East", "lat": 37.3025, "lng": -120.4655, "weight": 0.05, "highPriorityBias": 0.30},
    {"name": "Central Merced", "lat": 37.3202, "lng": -120.4748, "weight": 0.10, "highPriorityBias": 0.30},
    {"name": "North Neighborhood", "lat": 37.3512, "lng": -120.4769, "weight": 0.17, "highPriorityBias": 0.50},
    {"name": "West Neighborhood", "lat": 37.3339, "lng": -120.4897, "weight": 0.16, "highPriorityBias": 0.50},
    {"name": "East Neighborhood", "lat": 37.3225, "lng": -120.4551, "weight": 0.17, "highPriorityBias": 0.50},
    {"name": "Southwest Neighborhood", "lat": 37.2947, "lng": -120.4981, "weight": 0.12, "highPriorityBias": 0.50},
    {"name": "Southeast Neighborhood", "lat": 37.2863, "lng": -120.4428, "weight": 0.14, "highPriorityBias": 0.50},
    {"name": "Way north", "lat": 37.3725, "lng": -120.4549, "weight": 0.04, "highPriorityBias": 0.50},
]

def get_random_gaussian(mean, std_dev):
    """Generate Gaussian-distributed random number."""
    rand = sum(random.random() for _ in range(6))
    return mean + std_dev * (rand / 6 - 0.5) * 5

def get_weighted_hotspot():
    """Select a hotspot based on weights."""
    rand = random.random()
    cumulative = 0
    for hotspot in HOTSPOTS:
        cumulative += hotspot["weight"]
        if rand < cumulative:
            return hotspot
    return HOTSPOTS[-1]

def generate_mock_calls(count=500):
    """Generate mock emergency calls clustered around hotspots."""
    calls = []
    for i in range(count):
        hotspot = get_weighted_hotspot()
        lat = get_random_gaussian(hotspot["lat"], SIGMA_DEVIATION)
        lng = get_random_gaussian(hotspot["lng"], SIGMA_DEVIATION)
        is_high = random.random() < hotspot["highPriorityBias"]
        
        calls.append({
            "id": f"call-{i}-{random.random()}",
            "lat": lat,
            "lng": lng,
            "type": "HIGH" if is_high else "LOW",
            "intensity": 0.8 if is_high else 0.4,
            "timestamp": (datetime.now() - timedelta(days=random.randint(0, 7))).isoformat()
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
        context_data = {
        "num_ambulances": int(data.get("num_ambulances", 1)),
        "heatmap_data": generate_mock_calls(500)
    }
        prediction_query = data.get('prediction_query', '')
        
        if not prediction_query:
            return jsonify({"error": "Prediction query is required."}), 400

        result = api_service.generate_prediction(context_data, prediction_query)
        return jsonify({"prediction": result})
    except Exception as e:
        app.logger.error(f"Prediction error: {e}")
        return jsonify({"error": f"Unexpected server error: {str(e)}"}), 500

# --- React Heatmap Routes ---
@app.route('/heatmap')
def heatmap():
    """Serve React heatmap build."""
    return send_from_directory(REACT_BUILD_DIR, 'index.html')

@app.route('/heatmap/<path:path>')
def heatmap_assets(path):
    """Serve React static assets (JS, CSS, etc)."""
    return send_from_directory(REACT_BUILD_DIR, path)

# --- API endpoint for heatmap data ---
@app.route('/api/calls', methods=['GET'])
def get_calls():
    """Return emergency call data as JSON."""
    count = request.args.get('count', 500, type=int)
    calls = generate_mock_calls(count)
    return jsonify(calls)

if __name__ == '__main__':
    app.run(debug=True)