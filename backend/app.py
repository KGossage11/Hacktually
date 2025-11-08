import os
import sys
from flask import Flask, render_template, request, jsonify

# Add the parent directory to the path for module discovery 
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Import the service (which contains the prediction logic)
import api_service

# --- Key Consolidation: Load the single shared API Key ---
# This key will be used for both the client-side Maps JavaScript API and the server-side Routes API.
# IMPORTANT: This must be set as an environment variable named 'MAP_API_KEY'.
MAP_API_KEY_ENV = os.environ.get('MAP_API_KEY', 'KEY_NOT_SET_IN_ENVIRONMENT')

# Initialize Flask App
template_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'templates'))
app = Flask(__name__, template_folder=template_dir)

@app.route('/')
def index():
    """
    Serves the main HTML prediction interface and injects the Maps API key 
    via Jinja templating, reading the key securely from environment variables.
    """
    # Pass the single shared key to the template
    return render_template('index.html', maps_js_api_key=MAP_API_KEY_ENV)

@app.route('/predict', methods=['POST'])
def predict():
    """Endpoint for generating the ambulance placement prediction."""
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
        return jsonify({"error": f"An unexpected error occurred on the server: {str(e)}"}), 500

if __name__ == '__main__':
    # Adjust path for running directly from the backend directory
    try:
        from api_service import generate_prediction # Try direct import
    except ImportError:
        # Fallback for when running from the root
        from backend.api_service import generate_prediction 

    app.run(debug=True)