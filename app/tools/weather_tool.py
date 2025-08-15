# app/tools/weather_tool.py
import requests
from app.tools.base_tool import Tool

class WeatherTool(Tool):
    capability = "weather"
    def __init__(self):
        self.name = "weather"
        self.required = "city"
        self.description = "Fetches current weather for a given city using public API (wttr.in)."

    def run(self, city: str):
        # wttr.in allows plain text JSON or curl-like URLs
        url = f"https://wttr.in/{city}?format=j1"
        try:
            response = requests.get(url, timeout=5).json()
            current = response["current_condition"][0]
            temp = current["temp_C"]
            weather_desc = current["weatherDesc"][0]["value"]
            humidity = current["humidity"]
            return f"Weather in {city}: {weather_desc}, Temp: {temp}°C, Humidity: {humidity}%"
        except Exception as e:
            return f"Failed to fetch weather: {str(e)}"
