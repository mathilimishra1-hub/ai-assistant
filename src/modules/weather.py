import requests
from config import WEATHER_API_KEY


def get_weather(city):
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={WEATHER_API_KEY}&units=metric"
    response = requests.get(url).json()

    if response.get("cod") != 200:
        return "City not found."

    temp = response['main']['temp']
    desc = response['weather'][0]['description']

    return f"Temperature in {city} is {temp}°C with {desc}."
