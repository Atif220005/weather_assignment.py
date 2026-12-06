import json
import requests

url = "https://wttr.in/Dhaka?format=j1"

try:
    # Send a GET request to the API
    response = requests.get(url, timeout=10)
    response.raise_for_status()

    # Parse JSON response (also shows how the json module works on raw text)
    data = json.loads(response.text)

    # Extract current weather and city name
    current = data["current_condition"][0]
    city = data["nearest_area"][0]["areaName"][0]["value"]

    temp_c = current["temp_C"]
    description = current["weatherDesc"][0]["value"]
    humidity = current["humidity"]
    wind_speed = current["windspeedKmph"]

    # Display the formatted output
    print("Weather Information")
    print(f"City: {city}")
    print(f"Temperature: {temp_c}°C")
    print(f"Weather: {description}")
    print(f"Humidity: {humidity}%")
    print(f"Wind Speed: {wind_speed} km/h")

except requests.exceptions.RequestException as e:
    print(f"Network or HTTP error: {e}")
except (KeyError, IndexError, json.JSONDecodeError) as e:
    print(f"Error parsing weather data: {e}")