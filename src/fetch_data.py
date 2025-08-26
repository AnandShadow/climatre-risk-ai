"""
Module for fetching weather data from Open-Meteo API.
This module handles data collection and storage of weather information.
"""

from typing import Dict, Any
from pathlib import Path
import requests
import pandas as pd
from datetime import datetime


# Configuration for Mumbai, India
LATITUDE = 19.0760
LONGITUDE = 72.8777
BASE_URL = "https://api.open-meteo.com/v1/forecast"
DATA_DIR = Path(__file__).parent.parent / "data"


def get_weather_url() -> str:
    """
    Construct the weather API URL for Open-Meteo.
    
    Returns:
        str: Formatted URL for the API request
    """
    return (f"{BASE_URL}?"
            f"latitude={LATITUDE}&longitude={LONGITUDE}"
            "&hourly=temperature_2m,relative_humidity_2m,pressure_msl"
            "&timezone=auto")


def fetch_current_weather() -> Dict[str, Any]:
    """
    Fetch current weather data from Open-Meteo API.
    
    Returns:
        Dict[str, Any]: Weather data including temperature and humidity
        
    Raises:
        requests.RequestException: If the API request fails
    """
    try:
        response = requests.get(get_weather_url())
        response.raise_for_status()
        data = response.json()

        # Get the most recent data point
        current_index = -1  # Last element in the hourly data
        
        weather_data = {
            "location": "Mumbai",
            "timestamp": datetime.now().isoformat(),
            "temperature": data["hourly"]["temperature_2m"][current_index],
            "humidity": data["hourly"]["relative_humidity_2m"][current_index],
            "pressure": data["hourly"]["pressure_msl"][current_index]
        }

        # Ensure data directory exists
        DATA_DIR.mkdir(parents=True, exist_ok=True)
        
        # Create DataFrame and save to CSV
        df = pd.DataFrame([weather_data])
        csv_path = DATA_DIR / "current_weather.csv"
        
        # Write headers if file doesn't exist
        df.to_csv(
            csv_path,
            mode="a",
            header=not csv_path.exists(),
            index=False
        )
        
        print("✅ Weather data saved:", weather_data)
        return weather_data

    except requests.RequestException as e:
        print(f"❌ Error fetching weather data: {e}")
        raise


if __name__ == "__main__":
    fetch_current_weather()
