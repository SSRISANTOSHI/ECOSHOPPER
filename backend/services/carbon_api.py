import requests
from config import Config

def calculate_impact(product_info):
    headers = {
        "Authorization": f"Bearer {Config.CARBON_API_KEY}",
        "Content-Type": "application/json"
    }

    # Example: assume packaging + transport factors for demo
    payload = {
        "type": "electricity",
        "electricity_unit": "kwh",
        "electricity_value": 1.0,  # Dummy value for now
        "country": "us"
    }

    response = requests.post(f"{Config.CARBON_API_URL}/estimates", json=payload, headers=headers)

    if response.status_code != 200:
        return {"eco_score": "Unknown", "carbon_kg": "N/A"}

    data = response.json()

    carbon_kg = data.get("data", {}).get("attributes", {}).get("carbon_kg", 0)
    eco_score = max(0, 100 - int(carbon_kg * 10))  # Simple formula

    return {
        "carbon_kg": carbon_kg,
        "eco_score": eco_score
    }
