import requests
import json
import time

# NOTE: The API key is assumed to be handled by the execution environment.
# We leave it empty here as per instructions.
API_KEY = ""
MODEL_NAME = "gemini-2.5-flash-preview-09-2025"
API_URL = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL_NAME}:generateContent?key={API_KEY}"

def generate_prediction(context_data: str, prediction_query: str) -> str:
    """
    Calls the Gemini API to generate a predictive analysis based on the provided context.

    Args:
        context_data: Historical data or context for the model to analyze.
        prediction_query: The specific question or forecast requested.

    Returns:
        The generated prediction text (in Markdown format).
    """
    full_prompt = f"Historical Context Data:\n{context_data}\n\nPrediction Query:\n{prediction_query}"

    # System instruction defines the model's persona and output format
    system_prompt = (
        "You are a highly skilled, objective predictive analyst. Your task is to analyze the "
        "provided historical data and generate a well-reasoned, concise forecast or prediction "
        "based ONLY on the data and query given. Structure your response clearly with a "
        "'Prediction', 'Reasoning/Analysis', and 'Risk Factors'. If the data is insufficient, "
        "state the limitations clearly. Use Markdown for formatting."
    )

    payload = {
        "contents": [{"parts": [{"text": full_prompt}]}],
        "systemInstruction": {"parts": [{"text": system_prompt}]}
        # We do not use tools/grounding here as the analysis must be based on user-provided data.
    }

    headers = {
        'Content-Type': 'application/json'
    }

    # Implement exponential backoff for robust API calls
    max_retries = 5
    for attempt in range(max_retries):
        try:
            response = requests.post(API_URL, headers=headers, data=json.dumps(payload), timeout=30)
            
            # Check for rate limiting (429) and retry
            if response.status_code == 429:
                if attempt < max_retries - 1:
                    wait_time = (2 ** attempt) + (time.time() % 1)
                    print(f"Rate limit hit (429). Retrying in {wait_time:.2f}s...")
                    time.sleep(wait_time)
                    continue
                else:
                    response.raise_for_status() # Re-raise if max retries reached

            response.raise_for_status() # Raise an exception for bad status codes (4xx or 5xx)

            result = response.json()
            
            # Extract the prediction text
            candidate = result.get('candidates', [{}])[0]
            prediction_text = candidate.get('content', {}).get('parts', [{}])[0].get('text')

            if prediction_text:
                return prediction_text
            else:
                return "Error: Prediction content was empty or structured incorrectly."

        except requests.exceptions.RequestException as e:
            if attempt < max_retries - 1:
                wait_time = (2 ** attempt) + (time.time() % 1)
                print(f"Request failed. Retrying in {wait_time:.2f}s... Error: {e}")
                time.sleep(wait_time)
            else:
                return f"Error: API call failed after multiple retries. Details: {e}"
    
    return "Error: Maximum API retries reached."

if __name__ == '__main__':
    # Simple test case for the module
    test_context = "Sales in Q1: 100k, Q2: 120k, Q3: 90k. Marketing budget was cut in Q3."
    test_query = "Predict Q4 sales and factors influencing the prediction."
    print("--- Running Test Prediction ---")
    result = generate_prediction(test_context, test_query)
    print("\nGenerated Result:\n")
    print(result)