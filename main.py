import requests
import os
from dotenv import load_dotenv

#Load API key
load_dotenv()
api_key = os.getenv("OWM_API_KEY")


# Base URL
base_url = "https://api.openweathermap.org/data/2.5/weather"

# Get user input
city = input("Enter city: ")
units = input("Enter units (standard/metric/imperial): ")

# Build full URL
url = f"{base_url}?q={city}&appid={api_key}&units={units}"

print("Request URL:", url)