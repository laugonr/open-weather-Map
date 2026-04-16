import requests
import os
from dotenv import load_dotenv

# Load API key
load_dotenv()
api_key = os.getenv("OWM_API_KEY")

base_url = "https://api.openweathermap.org/data/2.5/weather"


def get_weather(city, units):
    url = f"{base_url}?q={city}&appid={api_key}&units={units}"
    response = requests.get(url)
    return response.json()


def display_weather(data):
    city_name = data.get("name")
    country = data.get("sys", {}).get("country")

    temperature = data.get("main", {}).get("temp")
    humidity = data.get("main", {}).get("humidity")

    wind_speed = data.get("wind", {}).get("speed")

    weather_list = data.get("weather")
    description = weather_list[0].get("description") if weather_list else "No data"

    print("\n** Weather Info **")
    print(f"Location: {city_name}, {country}")
    print(f"Temperature: {temperature}")
    print(f"Humidity: {humidity}%")
    print(f"Wind Speed: {wind_speed}")
    print(f"Condition: {description}\n")


def main():
    while True:
        city = input("Enter city (or type 'close' to quit): ")
        if city.lower() == "close":
            print("Goodbye!")
            break

        units = input("Enter units (standard/metric/imperial): ")

        data = get_weather(city, units)

        if data.get("cod") != 200:
            print("Error:", data.get("message"))
            print("Please enter a valid city name.\n")
            continue

        display_weather(data)


if __name__ == "__main__":
    main()