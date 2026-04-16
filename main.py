import requests
import os
from dotenv import load_dotenv

#Load API key
load_dotenv()
api_key = os.getenv("OWM_API_KEY")
print("Loaded API Key:", api_key)


# Base URL
base_url = "https://api.openweathermap.org/data/2.5/weather"

# Get user input
city = input("Enter city: ")
units = input("Enter units (standard/metric/imperial): ")

# Build full URL
url = f"{base_url}?q={city}&appid={api_key}&units={units}"

print("Request URL:", url)

#send request to API
response = requests.get(url)

#convert response to JSON
data = response.json()

#Print raw data 
print("\nRaw Data:")
print(data)

city_name = data.get("name")
country = data.get("sys", {}).get("country")

temperature = data.get("main", {}).get("temp")
humidity = data.get("main", {}).get("humidity")

wind_speed = data.get("wind", {}).get("speed")
description = data.get("weather")[0].get("description")

#print output 
print ("\n** Weather Info **")
print(f"Location: {city_name}, {country}")
print(f"Temperature: {temperature}")
print(f"Humditiy: {humidity}%")
print(f"Wind Speed:{wind_speed}")
print(f"Condition: {description}")