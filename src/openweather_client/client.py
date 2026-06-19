import os
import requests
from dotenv import load_dotenv, find_dotenv
from typing import Tuple
from .models import AirPollutionResponse
from .exceptions import InvalidAPIKeyError, APIRequestError, LocationNotFoundError

load_dotenv(find_dotenv())

class AirPollutionClient:
    def __init__(self):
        # Pull the key from the environment variables
        self.api_key = os.getenv("OPEN_WEATHER_API_KEY")
        # Initialize persistent HTTP session
        self.session = requests.Session()
    
    def _make_request(self, url: str, params: dict) -> requests.Response:
        """Internal helper to safely make HTTP requests and handle errors centrally."""
        try:
            response = self.session.get(url, params=params)
            response.raise_for_status()
            return response
        except requests.exceptions.HTTPError as e:
            if e.response is not None and e.response.status_code == 401:
                raise InvalidAPIKeyError("Invalid API Key. Please check your .env file setup.") from e
            
            status = e.response.status_code if e.response is not None else "Unknown"
            raise APIRequestError(f"OpenWeather API call failed with status {status}") from e
    
    def _get_coords(self, city_name: str, state_code: str = "", country_code: str = "") -> Tuple:
        
        url = "http://api.openweathermap.org/geo/1.0/direct"

        # Format the query string 'q' using arguments
        # If state or country are provided, combine them with commas
        query_string = city_name
        if state_code:
            query_string += f",{state_code}"
        if country_code:
            query_string += f",{country_code}"
        
        # Map arguments cleanly to the expected API keys
        params = {
                "q": query_string,
                "limit": 1,
                "appid": self.api_key, 
                }
        
        # Pass the params dictionary directly to the session
        response = self._make_request(url=url, params=params)

        # Extract the data payload
        data = response.json()

        if not data:
            raise LocationNotFoundError(f"Location '{query_string}' could not be geocoded.")

        return (data[0]['lat'], data[0]['lon'])

    def get_pollution(self, city_name: str, state_code: str = "", country_code: str = "") -> AirPollutionResponse:
        
        lat, lon = self._get_coords(city_name, state_code, country_code)

        url = "http://api.openweathermap.org/data/2.5/air_pollution"
        
        params = {
            "lat": lat,
            "lon": lon,
            "appid": self.api_key
        }

        response = self._make_request(url=url, params=params)

        data = response.json()
        if not data.get("list"):
            raise APIRequestError(f"Pollution data for '{city_name}' cannot be retrieved")
        
        validated_report = AirPollutionResponse(**data)

        return validated_report

if __name__ == "__main__":
    client = AirPollutionClient()
    try:
        # Give it a city
        report = client.get_pollution("Seattle")
        
        # Access the validated data using dot-notation!
        aqi = report.list[0].main.aqi
        pm25 = report.list[0].components.pm25
        
        print(f"Success! Seattle AQI is {aqi} with a PM2.5 level of {pm25}")
        
    except Exception as e:
        print(f"An error occurred: {e}")