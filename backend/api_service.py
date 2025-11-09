import requests
import json
import time
import os
from datetime import datetime, timedelta
import traceback
import pytz


# --- API Configuration ---
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", "")
MAP_API_KEY = os.environ.get('MAP_API_KEY', 'KEY_NOT_SET_IN_ENVIRONMENT')
GEMINI_MODEL_NAME = "gemini-2.0-flash-exp"
GEMINI_API_URL = f"https://generativelanguage.googleapis.com/v1beta/models/{GEMINI_MODEL_NAME}:generateContent?key={GEMINI_API_KEY}"
MAPS_API_URL = "https://routes.googleapis.com/directions/v2:computeRoutes"

# --- Fixed Hospital Destination ---
HOSPITAL_DESTINATION = "Mercy Medical Center Merced, 333 Mercy Ave, Merced, CA 95340"
HOSPITAL_COORDS = {"lat": 37.339851741440135, "lng": -120.46727960338777}
PACIFIC_TIMEZONE = pytz.timezone('America/Los_Angeles')

def get_travel_time_from_coords(lat: float, lng: float) -> dict:
    """
    Get travel time from specific coordinates to the hospital (with full debug logging).
    """
    print(f"[DEBUG] get_travel_time_from_coords() called with lat={lat}, lng={lng}")

    # Check Maps API key
    if 'KEY_NOT_SET' in MAP_API_KEY or not MAP_API_KEY.strip():
        print("[ERROR] MAP_API_KEY is not set or invalid.")
        return {"error": "Maps API key is not configured."}

    # Prepare departure time and payload
    currtime = datetime.now(PACIFIC_TIMEZONE)
    futuretime = currtime + timedelta(minutes=5)
    departure_time_iso = futuretime.isoformat()
    print(f"[DEBUG] Departure time (ISO): {departure_time_iso}")

    payload = {
        "origin": {
            "location": {
                "latLng": {"latitude": lat, "longitude": lng}
            }
        },
        "destination": {
            "location": {
                "latLng": {
                    "latitude": HOSPITAL_COORDS["lat"],
                    "longitude": HOSPITAL_COORDS["lng"]
                }
            }
        },
        "travelMode": "DRIVE",
        "routingPreference": "TRAFFIC_AWARE_OPTIMAL",
        "departureTime": departure_time_iso,
        "computeAlternativeRoutes": False
    }

    headers = {
        "Content-Type": "application/json",
        "X-Goog-Api-Key": MAP_API_KEY,
        "X-Goog-FieldMask": "routes.duration,routes.localizedValues.duration.text"
    }

    print(f"[DEBUG] Sending POST to {MAPS_API_URL}")
    print(f"[DEBUG] Headers: {headers}")
    print(f"[DEBUG] Payload: {json.dumps(payload, indent=2)}")

    try:
        response = requests.post(
            MAPS_API_URL,
            headers=headers,
            data=json.dumps(payload),
            timeout=10
        )
        print(f"[DEBUG] Response status: {response.status_code}")

        if response.status_code != 200:
            print(f"[ERROR] Maps API error {response.status_code}: {response.text}")
            response.raise_for_status()

        data = response.json()
        print(f"[DEBUG] Response JSON: {json.dumps(data, indent=2)}")

        route = data.get("routes", [{}])[0]
        if not route:
            print("[WARN] No route found in API response.")
            return {"error": "No route found."}

        duration_seconds = int(route.get("duration", "0s").replace("s", ""))
        duration_text = route.get("localizedValues", {}).get("duration", {}).get("text", "N/A")

        print(f"[DEBUG] Duration parsed: {duration_seconds}s ({duration_text})")

        return {
            "duration_seconds": duration_seconds,
            "duration_text": duration_text,
            "coordinates": {"lat": lat, "lng": lng}
        }

    except requests.exceptions.RequestException as e:
        print(f"[ERROR] Maps API request failed: {e}")
        return {"error": f"Maps API request failed: {e}"}




def analyze_heatmap_and_recommend(heatmap_data: list, num_ambulances: int, prediction_query: str) -> str:
    """
    Analyzes the current emergency call heatmap and recommends optimal ambulance staging locations.
    Uses Gemini to process the spatial data and suggest coordinates.
    """

    print("\n[DEBUG] --- analyze_heatmap_and_recommend START ---")
    print(f"[DEBUG] Heatmap data length: {len(heatmap_data)} | Ambulances: {num_ambulances}")
    print(f"[DEBUG] Prediction query: {prediction_query[:100]}...")  # limit for readability
    
    GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", "")
    print("[DEBUG] Environment variables loaded:")
    for k, v in os.environ.items():
        if "GEMINI" in k.upper():
            print(f"   {k} = {v[:6]}..." if v else f"   {k} = (empty)")
    if not GEMINI_API_KEY:
        print("[ERROR] Gemini API key is missing.")
        return "Error: Gemini API key is not configured."

    # 1. Prepare heatmap summary for Gemini
    high_priority_calls = [call for call in heatmap_data if call.get('type') == 'HIGH']
    low_priority_calls = [call for call in heatmap_data if call.get('type') == 'LOW']
    print(f"[DEBUG] High-priority calls: {len(high_priority_calls)} | Low-priority calls: {len(low_priority_calls)}")

    # Calculate geographic center of high-priority calls
    if high_priority_calls:
        avg_lat = sum(call['lat'] for call in high_priority_calls) / len(high_priority_calls)
        avg_lng = sum(call['lng'] for call in high_priority_calls) / len(high_priority_calls)
        high_priority_center = f"Center: ({avg_lat:.4f}, {avg_lng:.4f})"
    else:
        high_priority_center = "No high-priority calls"
    
    # Group calls by approximate zones (simple clustering for context)
    call_summary = f"""
Current Emergency Call Distribution ({len(heatmap_data)} total calls):
- High Priority Calls: {len(high_priority_calls)} ({high_priority_center})
- Low Priority Calls: {len(low_priority_calls)}
- Geographic Bounds: Latitude [37.20 to 37.38], Longitude [-120.58 to -120.38]
- Hospital Location: {HOSPITAL_COORDS['lat']}, {HOSPITAL_COORDS['lng']}

Sample High-Priority Call Locations (first 20):
"""
    for i, call in enumerate(high_priority_calls[:20]):
        call_summary += f"  Call {i+1}: ({call['lat']:.5f}, {call['lng']:.5f})\n"
    
    # 2. Build the Gemini prompt
    system_prompt = f"""You are an expert Emergency Medical Services (EMS) logistics optimizer for Merced, California.

Your task is to analyze the current distribution of emergency calls and recommend the OPTIMAL coordinates for staging {num_ambulances} ambulance(s).

CRITICAL REQUIREMENTS:
1. You MUST provide EXACTLY {num_ambulances} unique staging location(s)
2. Each location MUST be specified as precise GPS coordinates in Merced, CA
3. Coordinates must be within bounds: Latitude [37.20 to 37.38], Longitude [-120.58 to -120.38]
4. Your response MUST start with "RECOMMENDED STAGING LOCATIONS:" followed by a numbered list
5. Each location must be formatted EXACTLY as: "Location N: (latitude, longitude) - Brief justification"
6. Prioritize proximity to high-priority call clusters while maintaining good coverage
7. Consider travel time to the hospital at {HOSPITAL_COORDS['lat']}, {HOSPITAL_COORDS['lng']}

Example response format:
RECOMMENDED STAGING LOCATIONS:
Location 1: (37.3086, -120.4923) - Central to downtown high-priority cluster
Location 2: (37.3512, -120.4769) - Coverage for northern residential area
"""

    full_prompt = f"""
{call_summary}

Number of Available Ambulances: {num_ambulances}

Additional Context/Query: {prediction_query}

Please analyze this data and recommend the optimal staging coordinates.
"""

    payload = {
        "contents": [{"parts": [{"text": full_prompt}]}],
        "systemInstruction": {"parts": [{"text": system_prompt}]}
    }

    headers = {'Content-Type': 'application/json'}

    print("[DEBUG] Gemini API URL:", GEMINI_API_URL)
    print("[DEBUG] Payload size:", len(json.dumps(payload)))

    # 3. Execute API Call with Exponential Backoff
    max_retries = 5
    for attempt in range(max_retries):
        print(f"[DEBUG] Attempt {attempt+1}/{max_retries}")
        try:
            response = requests.post(GEMINI_API_URL, headers=headers, data=json.dumps(payload), timeout=30)
            print(f"[DEBUG] HTTP status: {response.status_code}")


            if response.status_code == 429:
                print("[WARN] Rate limit hit. Retrying with backoff...")
                time.sleep((2 ** attempt) + (time.time() % 1))
                continue

            response.raise_for_status()
            result = response.json()
            print(f"[DEBUG] Raw Gemini response keys: {list(result.keys())}")
            
            candidate = result.get('candidates', [{}])[0]
            prediction_text = candidate.get('content', {}).get('parts', [{}])[0].get('text')

            if prediction_text:
                print("[DEBUG] Successfully received prediction text from Gemini.")
                # 4. Validate and get traffic data for recommended locations
                enhanced_response = validate_and_enhance_recommendations(prediction_text)
                print("[DEBUG] --- analyze_heatmap_and_recommend END ---\n")
                return enhanced_response
            else:
                print("[ERROR] Gemini response missing text content.")
                return "Error: Prediction content was empty or structured incorrectly."

        except requests.exceptions.RequestException as e:
            print(f"[ERROR] Request failed on attempt {attempt+1}: {e}")
            time.sleep((2 ** attempt) + (time.time() % 1))
            continue
        except Exception as e:
            print(f"[ERROR] Unexpected error: {e}")
            traceback.print_exc()
            break
    
    print("[ERROR] Maximum retries reached for Gemini API.")
    print("[DEBUG] --- analyze_heatmap_and_recommend END ---\n")
    return "Error: Maximum API retries reached."


def validate_and_enhance_recommendations(gemini_response: str) -> str:
    """
    Parse coordinates from Gemini's response and add real-time traffic validation.
    """
    import re
    
    # Extract coordinates using regex
    coord_pattern = r'Location \d+:\s*\(([0-9.-]+),\s*([0-9.-]+)\)'
    matches = re.findall(coord_pattern, gemini_response)
    
    if not matches:
        return gemini_response + "\n\n[Note: Could not validate coordinates with traffic data]"
    
    enhanced_response = gemini_response + "\n\n--- REAL-TIME TRAFFIC VALIDATION ---\n"
    
    for i, (lat_str, lng_str) in enumerate(matches, 1):
        try:
            lat = float(lat_str)
            lng = float(lng_str)
            
            traffic_data = get_travel_time_from_coords(lat, lng)
            
            if traffic_data.get("error"):
                enhanced_response += f"\nLocation {i}: Traffic data unavailable - {traffic_data['error']}\n"
            else:
                enhanced_response += f"\nLocation {i} → Hospital: {traffic_data['duration_text']} in current traffic\n"
                
        except ValueError:
            enhanced_response += f"\nLocation {i}: Invalid coordinates format\n"
    
    return enhanced_response

def generate_prediction(context_data: dict, prediction_query: str) -> str:
    print("\n[DEBUG] --- generate_prediction START ---")
    """
    High-level prediction function that orchestrates heatmap analysis and
    Gemini model recommendation.

    Args:
        context_data (dict): Contains 'heatmap_data' and 'num_ambulances' fields.
        prediction_query (str): The user query or additional context.

    Returns:
        str: Gemini's recommendation (with traffic validation).
    """
    try:
        # Extract fields from context_data
        heatmap_data = context_data.get('heatmap_data', [])
        num_ambulances = context_data.get('num_ambulances', 1)
        print(f"[DEBUG] Received context data: {len(heatmap_data)} calls, {num_ambulances} ambulances")


        # Validate inputs
        if not isinstance(heatmap_data, list):
            return "Error: 'heatmap_data' must be a list of coordinate dictionaries."
        if not isinstance(num_ambulances, int) or num_ambulances <= 0:
            return "Error: 'num_ambulances' must be a positive integer."

        # Call Gemini-based analysis
        recommendation = analyze_heatmap_and_recommend(
            heatmap_data=heatmap_data,
            num_ambulances=num_ambulances,
            prediction_query=prediction_query
        )

        print("[DEBUG] --- generate_prediction END ---\n")
        return recommendation

    except Exception as e:
        print("[ERROR] Exception in generate_prediction:", e)
        traceback.print_exc()
        return f"Error: Failed to generate prediction ({e})"
