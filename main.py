"""Weather App - Stage 1: print the current weather for one city."""

import os

import requests
from dotenv import load_dotenv

# Load your API key from the .env file (so it never ends up on GitHub)
load_dotenv()
API_KEY = os.getenv("OPENWEATHER_API_KEY")
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"


def get_weather(city):
    """Ask the OpenWeatherMap API for the current weather in a city."""
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "imperial",  # use "metric" for Celsius
    }
    response = requests.get(BASE_URL, params=params, timeout=10)
    response.raise_for_status()  # stops with an error if the request failed
    return response.json()       # the API's answer, as a Python dictionary


def main():
    data = ""
    while True:
        city = input("Enter a city or type 'quit' to exit: ")
        if city.lower() == "quit":
            break
        try:
            data = get_weather(city) # Stage 2: let the user type the city
        except requests.exceptions.HTTPError: 
            print("Couldn't find weather for that city. Check the spelling and try again.")
            continue
        except requests.exceptions.ConnectionError:
            print("Couldn't connect — check your internet connection.")
            continue

        city_name = data["name"]
        temp = data["main"]["temp"]
        feels_like = data["main"]["feels_like"]
        description = data["weather"][0]["description"]

        print(f"Weather in {city_name}:")
        print(f"  {temp:.0f}°F (feels like {feels_like:.0f}°F)")
        print(f"  {description.capitalize()}")


if __name__ == "__main__":
    main()
