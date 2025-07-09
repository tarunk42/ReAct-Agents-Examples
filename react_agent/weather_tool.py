import aiohttp
from pydantic import BaseModel, Field
from langchain_core.tools import BaseTool
from typing import Optional, Type
import requests

import config


class WeatherToolInput(BaseModel):
    city: str = Field(description="The city to check the weather for.")
    country: Optional[str] = Field(description="Optional country code.", default=None)

class WeatherTool(BaseTool):
    name: str = "weather_tool"
    description: str = "Retrieves current weather information for a given location."
    args_schema: Type[BaseModel] = WeatherToolInput
    base_url: str = "https://api.openweathermap.org/data/2.5/weather"
    api_key: str

    def _run(
            self,
            city: str,
            country: Optional[str] = None
    ) -> str:
        """Synchronous weather lookup."""
        params = {
            "q": f"{city},{country}" if country else city,
            "appid": self.api_key,
            "units": "metric"
        }

        response = requests.get(self.base_url, params=params)
        
        if response.status_code == 200:
            data = response.json()
            temp = data["main"]["temp"]
            weather_desc = data["weather"][0]["description"].capitalize()
            return f"Current weather in {city}, {country or 'Unknown'}: {temp}°C and {weather_desc}."
        else:
            return f"Failed to retrieve weather data for {city}, {country or 'Unknown'}. Error: {response.text}"
        
    async def _arun(
            self,
            city: str,
            country: Optional[str] = None
    ) -> str:
        """Asynchronous weather lookup."""
        params = {
            "q": f"{city},{country}" if country else city,
            "appid": self.api_key,
            "units": "metric"
        }

        async with aiohttp.ClientSession() as session:
            async with session.get(self.base_url, params=params) as response:
                if response.status == 200:
                    data = await response.json()
                    temp = data["main"]["temp"]
                    weather_desc = data["weather"][0]["description"].capitalize()
                    return f"Current weather in {city}, {country or 'Unknown'}: {temp}°C and {weather_desc}."
                else:
                    return f"Failed to retrieve weather data for {city}, {country or 'Unknown'}. Error: {response.text}"
                


# weather_tool = WeatherTool(api_key=config.OPEN_WEATHER_API_KEY)
# weather_tool.run("London", "UK")