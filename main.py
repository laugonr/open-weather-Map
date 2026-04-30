import requests
import os
from dotenv import load_dotenv

# Load API key
load_dotenv()
api_key = os.getenv("OWM_API_KEY")

if not api_key:
    print("Error: OWM_API_KEY not found in environment variables. Please set it in a .env file.")
    exit(1)

base_url = "https://api.openweathermap.org/data/2.5/weather"
VALID_UNITS = ("standard", "metric", "imperial")


def get_weather(city, units):
    """Fetch weather data from OpenWeatherMap API."""
    if units not in VALID_UNITS:
        return {"cod": 400, "message": f"Invalid units '{units}'. Valid options: {', '.join(VALID_UNITS)}"}
    
    url = f"{base_url}?q={city}&appid={api_key}&units={units}"
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # Raise exception for bad status codes
        return response.json()
    except requests.exceptions.Timeout:
        return {"cod": 408, "message": "Request timed out. Please try again."}
    except requests.exceptions.RequestException as e:
        return {"cod": 500, "message": f"Network error: {str(e)}"}


def display_weather(data):
    """Display weather information in a formatted way."""
    try:
        city_name = data.get("name")
        country = data.get("sys", {}).get("country")

        main = data.get("main", {})
        temperature = main.get("temp")
        feels_like = main.get("feels_like")
        humidity = main.get("humidity")
        pressure = main.get("pressure")

        wind = data.get("wind", {})
        wind_speed = wind.get("speed")

        weather_list = data.get("weather", [])
        description = weather_list[0].get("description") if weather_list else "No data"

        print("\n☀️ Weather Info 🌙")
        print(f"Location: {city_name}, {country}")
        print(f"Temperature: {temperature}°")
        if feels_like:
            print(f"Feels like: {feels_like}°")
        print(f"Humidity: {humidity}%")
        if pressure:
            print(f"Pressure: {pressure} hPa")
        print(f"Wind Speed: {wind_speed} m/s")
        print(f"Condition: {description.capitalize()}\n")
    except KeyError as e:
        print(f"Error parsing weather data: Missing key {e}")


def main():
    """Main interactive loop for weather app."""
    print("Welcome to the Weather App!")
    while True:
        city = input("Enter city (or type 'close' to quit): ").strip()
        if city.lower() == "close":
            print("Goodbye!")
            break

        units = input("Enter units (standard/metric/imperial): ").strip().lower()

        data = get_weather(city, units)

        cod = data.get("cod")
        if cod != 200:
            message = data.get("message", "Unknown error")
            print(f"Error: {message}")
            continue

        display_weather(data)


if __name__ == "__main__":
    main()