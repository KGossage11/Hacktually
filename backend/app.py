from flask import Flask, render_template, request, jsonify
import api_service

app = Flask(__name__)

# Main route to serve the frontend HTML file
@app.route('/')
def index():
    return render_template('index.html')

# API endpoint for generating the prediction
@app.route('/predict', methods=['POST'])
def predict():
    """
    Receives context and query from the frontend, calls the API service,
    and returns the result as JSON.
    """
    try:
        data = request.get_json()
        context_data = data.get('context', '').strip()
        prediction_query = data.get('query', '').strip()

        if not context_data or not prediction_query:
            return jsonify({'error': 'Context Data and Prediction Query are required.'}), 400

        # Call the dedicated service layer function
        prediction_text = api_service.generate_prediction(context_data, prediction_query)

        # Check for service-level errors
        if prediction_text.startswith('Error:'):
            return jsonify({'error': prediction_text}), 500

        return jsonify({'prediction': prediction_text})

    except Exception as e:
        app.logger.error(f"An unexpected error occurred: {e}")
        return jsonify({'error': f'An internal server error occurred: {str(e)}'}), 500

if __name__ == '__main__':
    # You must install Flask and requests first:
    # pip install Flask requests
    # Then run: python app.py
    app.run(debug=True, port=5000)