"""
Module for fetching Air Quality Index (AQI) data from WAQI API.
"""

import os
from typing import Dict, Any
from pathlib import Path
import requests
import pandas as pd
from datetime import datetime


# Configuration
API_TOKEN = os.getenv(
    "WAQI_API_TOKEN",
    "0f8dc22e0cb4c12d56771e7c6c50aad0f2c691c6"
)
CITY = "Mumbai"  # change as needed
BASE_URL = "https://api.waqi.info/feed"
DATA_DIR = Path(__file__).parent.parent / "data"


def get_aqi_url(city: str) -> str:
    """
    Construct the AQI API URL.
    
    Args:
        city (str): Name of the city to get AQI data for
        
    Returns:
        str: Formatted URL for the API request
    """
    return f"{BASE_URL}/{city}/?token={API_TOKEN}"


def fetch_aqi() -> Dict[str, Any]:
    """
    Fetch current AQI data from WAQI API.
    
    Returns:
        Dict[str, Any]: AQI data including index and pollutants
        
    Raises:
        requests.RequestException: If the API request fails
    """
    try:
        response = requests.get(get_aqi_url(CITY))
        response.raise_for_status()
        data = response.json()

        if data["status"] != "ok":
            raise ValueError(f"API returned error: {data}")

        aqi_data = {
            "city": CITY,
            "timestamp": datetime.now().isoformat(),
            "aqi": data["data"]["aqi"],
            "dominant_pollutant": data["data"].get("dominentpol", "N/A")
        }

        # Ensure data directory exists
        DATA_DIR.mkdir(parents=True, exist_ok=True)
        
        # Create DataFrame and save to CSV
        df = pd.DataFrame([aqi_data])
        csv_path = DATA_DIR / "aqi_data.csv"
        
        # Write headers if file doesn't exist
        df.to_csv(
            csv_path,
            mode="a",
            header=not csv_path.exists(),
            index=False
        )
        
        print("✅ AQI data saved:", aqi_data)
        return aqi_data

    except requests.RequestException as e:
        print(f"❌ Error fetching AQI data: {e}")
        raise
    except ValueError as e:
        print(f"❌ Error processing AQI data: {e}")
        raise


if __name__ == "__main__":
    fetch_aqi()
