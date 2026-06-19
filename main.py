import argparse
from src.openweather_client import (
    AirPollutionClient,
    LocationNotFoundError,
    InvalidAPIKeyError,
    APIRequestError
)

def main():
    parser = argparse.ArgumentParser(
        description="Fetch real-time air quality data for any city using OpenWeather.")
    
    # The '--city' argument is required to run the tool
    parser.add_argument(
        "-c", "--city",
        type=str,
        required=True,
        help="The name of the city (e.g. Seattle)"
    )
    # State and country are optional helpers
    parser.add_argument(
        "-s", "--state", 
        type=str, 
        default="", 
        help="Optional: Two-letter state code (e.g., WA)"
    )
    parser.add_argument(
        "-k", "--country", 
        type=str, 
        default="", 
        help="Optional: Two-letter country code (e.g., US)"
    )

    args = parser.parse_args()

    try:
        client = AirPollutionClient()
        print(f"Fetching air quality for {args.city}...")
        
        # Pass the parsed terminal flags straight into your method
        report = client.get_pollution(
            city_name=args.city, 
            state_code=args.state, 
            country_code=args.country
        )
        
        # Extract and display the data cleanly
        aqi = report.list[0].main.aqi
        gases = report.list[0].components
        
        print("\n==========================================")
        print(f"   AIR QUALITY REPORT: {args.city.upper()} ")
        print("==========================================")
        print(f"Coordinates: {report.coord.lat}, {report.coord.lon}")
        print(f"Air Quality Index (AQI): {aqi} / 5")
        
        # AQI Scale Context Helper
        aqi_labels = {1: "Good", 2: "Fair", 3: "Moderate", 4: "Poor", 5: "Very Poor"}
        print(f"Status: {aqi_labels.get(aqi, 'Unknown')}")
        print("------------------------------------------")
        print("Chemical Breakdown (Concentration in µg/m³):")
        print(f"  • Carbon Monoxide (CO):       {gases.co}")
        print(f"  • Nitrogen Monoxide (NO):     {gases.no}")
        print(f"  • Nitrogen Dioxide (NO2):     {gases.no2}")
        print(f"  • Ozone (O3):                 {gases.o3}")
        print(f"  • Sulfur Dioxide (SO2):       {gases.so2}")
        print(f"  • Ammonia (NH3):              {gases.nh3}")
        print("------------------------------------------")
        print("Particulate Matter:")
        print(f"  • PM2.5 (Fine Particles):     {gases.pm25}")
        print(f"  • PM10 (Coarse Particles):    {gases.pm10}")
        print("==========================================")

    
    except LocationNotFoundError as e:
        print(f"\n[Error] {e}")
        print("Please check your spelling or add a state/country code.")
    except InvalidAPIKeyError as e:
        print(f"\n[Configuration Error] {e}")
    except APIRequestError as e:
        print(f"\n[Network Error] {e}")
    except Exception as e:
        print(f"\n[Unexpected Error] {e}")

if __name__ == "__main__":
    main()