import requests
import json
import time
import os
from datetime import datetime

# --- API Configuration ---
# GEMINI_API_KEY is left blank as it's automatically supplied in the canvas environment.
GEMINI_API_KEY = ""
# Load the single shared Maps API Key from environment variables, now explicitly named 'MAP_API_KEY'.
MAP_API_KEY = "os.environ.get('MAP_API_KEY', 'KEY_NOT_SET_IN_ENVIRONMENT')" 
GEMINI_MODEL_NAME = "gemini-2.5-flash-preview-09-2025"
GEMINI_API_URL = f"https://generativelanguage.googleapis.com/v1beta/models/{GEMINI_MODEL_NAME}:generateContent?key={GEMINI_API_KEY}"
MAPS_API_URL = "https://routes.googleapis.com/directions/v2:computeRoutes"

# --- Fixed Merced Locations for Optimization ---
# The single, fixed hospital destination where all patients are taken.
HOSPITAL_DESTINATION = "Mercy Medical Center Merced, 333 Mercy Ave, Merced, CA 95340"

# Hypothetical list of potential standby staging sites (Origin points for traffic calculation).
POTENTIAL_STAGING_SITES = {
    "North Campus Site": "1200 E Yosemite Ave, Merced, CA 95340",
    "Downtown Fire Station 51": "1940 M St, Merced, CA 95340",
    "South Fire Station 53": "323 W 18th St, Merced, CA 95340",
    "East Side Site": "2600 G St, Merced, CA 95340"
}

# --- Default Context Data (Simulating a database retrieval of heatmaps/pop data) ---
DEFAULT_CONTEXT_DATA = """
Current Operational Context (Time: Afternoon Peak Traffic):
Call Density Heatmap:
- High risk zone 1: Near Highway 99/Yosemite Ave intersection (high volume commercial/transport).
- High risk zone 2: Downtown core (high population density).
- Medium risk: Area surrounding UC Merced (student population).
- Low risk: Eastern residential areas.
Population Density:
- Highest in the Downtown and Southern sectors.
- Moderate in the Northern and Western sectors.
Available Ambulance Unit Count: 1 unit available for staging.
"""

def get_real_time_travel_time(origin_name: str, origin_address: str, destination_address: str) -> dict:
    """
    Calls the Google Maps Routes API to get real-time travel time in traffic from one site 
    to the hospital. This function calculates the travel time for a single pair (Origin -> Destination).
    """
    # Check if the key was successfully loaded from the environment
    if 'KEY_NOT_SET' in MAP_API_KEY:
        return {"site": origin_name, "error": "Maps API key is not configured in the environment variables."}

    # Use current time as the departure time to get true real-time traffic
    departure_time_iso = datetime.now().isoformat() + "Z"

    payload = {
        "origin": {"address": origin_address},
        "destination": {"address": destination_address},
        "travelMode": "DRIVE",
        "routingPreference": "TRAFFIC_AWARE_OPTIMAL", # Essential for real-time traffic calculation
        "departureTime": departure_time_iso,
        "computeAlternativeRoutes": False,
    }

    headers = {
        'Content-Type': 'application/json',
        'X-Goog-Api-Key': MAP_API_KEY,
        # Request only necessary fields to reduce latency and cost
        'X-Goog-FieldMask': 'routes.duration,routes.localizedValues.duration.text'
    }

    try:
        response = requests.post(MAPS_API_URL, headers=headers, data=json.dumps(payload), timeout=10)
        response.raise_for_status()
        data = response.json()

        # Extract the primary route details
        route = data.get('routes', [{}])[0]
        if route:
            # Duration is returned as a string like "300s". We convert it to integer seconds.
            duration_seconds = int(route.get('duration', '0s').replace('s', ''))
            duration_text = route.get('localizedValues', {}).get('duration', {}).get('text', 'N/A')
            
            return {
                "site": origin_name,
                "duration_seconds": duration_seconds,
                "duration_text": duration_text,
            }
        else:
            return {"site": origin_name, "error": "No route found."}
    except requests.exceptions.RequestException as e:
        return {"site": origin_name, "error": f"Maps API request failed: {e}"}


def generate_prediction(context_data_ignored: str, prediction_query: str) -> str:
    """
    Gathers all real-time traffic data, combines it with historical context, and calls the Gemini API.
    Note: context_data_ignored is ignored; DEFAULT_CONTEXT_DATA is used internally.
    """
    
    # 1. Gather Real-Time Traffic Data for ALL staging sites
    traffic_results = []
    
    # Loop through each potential site to find the current fastest route to the hospital
    for site_name, site_address in POTENTIAL_STAGING_SITES.items():
        result = get_real_time_travel_time(site_name, site_address, HOSPITAL_DESTINATION)
        traffic_results.append(result)

    # 2. Format Traffic Data into a clean string for the Gemini prompt
    traffic_context = (
        f"\n--- Real-Time Travel Times to Hospital ({HOSPITAL_DESTINATION}) at {datetime.now().strftime('%H:%M:%S')} ---\n"
    )
    
    for result in traffic_results:
        if result.get("error"):
            traffic_context += f"Site: {result['site']} | STATUS: ERROR - {result['error']}\n"
        else:
            traffic_context += (
                f"Site: {result['site']} | Time in Traffic: {result['duration_text']} ({result['duration_seconds']}s)\n"
            )
            
    traffic_context += "----------------------------------------------------------------\n"

    # 3. Combine all data for the final Gemini API call
    # Use the internal DEFAULT_CONTEXT_DATA instead of the frontend input
    full_prompt = (
        f"GOAL: Recommend the single best ambulance staging site based on all context provided. "
        f"The best site minimizes overall expected response time, considering:\n"
        f"1. Call Density/Population (from Historical Context Data).\n"
        f"2. Travel Time to the Hospital (from Real-Time Travel Data).\n"
        f"Use the travel time data to break any ties or prioritize sites with faster transport times, "
        f"even if they are slightly further from a call hotspot.\n\n"
        
        f"Historical and Call Density Context (Heatmaps/Population):\n{DEFAULT_CONTEXT_DATA}\n"
        f"{traffic_context}\n"
        f"Specific Prediction Query:\n{prediction_query}"
    )

    # 4. Gemini API Call Setup
    system_prompt = (
        "You are an expert Emergency Services Optimization Analyst for the city of Merced. "
        "Analyze the provided historical call data, population density, and crucial real-time travel times "
        "to the main hospital. Your final recommendation must prioritize the site that achieves the best "
        "balance between proximity to high-risk areas (from the heatmaps) AND the fastest transport time "
        "to the hospital. Your response MUST start with 'Recommended Staging Site: [SITE NAME]'."
    )

    payload = {
        "contents": [{"parts": [{"text": full_prompt}]}],
        "systemInstruction": {"parts": [{"text": system_prompt}]}
    }

    headers = { 'Content-Type': 'application/json' }

    # 5. Execute API Call with Exponential Backoff
    max_retries = 5
    for attempt in range(max_retries):
        try:
            response = requests.post(GEMINI_API_URL, headers=headers, data=json.dumps(payload), timeout=30)
            
            if response.status_code == 429:
                time.sleep((2 ** attempt) + (time.time() % 1))
                continue

            response.raise_for_status()
            result = response.json()
            
            candidate = result.get('candidates', [{}])[0]
            prediction_text = candidate.get('content', {}).get('parts', [{}])[0].get('text')

            if prediction_text:
                return prediction_text
            else:
                return "Error: Prediction content was empty or structured incorrectly."

        except requests.exceptions.RequestException as e:
            time.sleep((2 ** attempt) + (time.time() % 1))
            continue
    
    return "Error: Maximum API retries reached."