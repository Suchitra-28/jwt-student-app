import requests
import json

def get_current_weather(latitude: float, longitude: float) -> dict:
    """
    Fetches the current weather for given coordinates using the Open-Meteo API.
    
    Args:
        latitude (float): The latitude of the location.
        longitude (float): The longitude of the location.
        
    Returns:
        dict: A dictionary containing the current weather data, or None if an error occurs.
    """
    # Open-Meteo API endpoint (free and requires no API key)
    url = (
        f"https://api.open-meteo.com/v1/forecast?"
        f"latitude={latitude}&longitude={longitude}"
        f"&current=temperature_2m,wind_speed_10m,relative_humidity_2m"
    )
    
    try:
        # Send a GET request to the API
        response = requests.get(url)
        
        # Raise an exception if the HTTP request returned an unsuccessful status code
        response.raise_for_status()
        
        # Parse the JSON response into a Python dictionary
        weather_data = response.json()
        return weather_data
        
    except requests.exceptions.RequestException as e:
        print(f"An error occurred while fetching data: {e}")
        return None

def display_weather(city_name: str, latitude: float, longitude: float):
    """
    Fetches and neatly prints the weather data for a city.
    """
    print(f"--- Fetching weather for {city_name} ---")
    data = get_current_weather(latitude, longitude)
    
    if data and "current" in data:
        current = data["current"]
        temp = current["temperature_2m"]
        wind = current["wind_speed_10m"]
        humidity = current["relative_humidity_2m"]
        
        # Note: Open-Meteo returns temperature in Celsius by default
        print(f"Temperature : {temp}°C")
        print(f"Humidity    : {humidity}%")
        print(f"Wind Speed  : {wind} km/h")
    else:
        print("Could not retrieve weather data.")
    print("-" * 35 + "\n")

if __name__ == "__main__":
    # Coordinates for a few cities around the world
    cities = [
        {"name": "London", "lat": 51.5074, "lon": -0.1278},
        {"name": "New York", "lat": 40.7128, "lon": -74.0060},
        {"name": "Tokyo", "lat": 35.6762, "lon": 139.6503}
    ]
    
    # Loop through the cities and display the weather
    for city in cities:
        display_weather(city["name"], city["lat"], city["lon"])