# OpenWeather Air Quality Client

A strongly-typed, object-oriented Python package and CLI tool for the OpenWeatherMap Air Pollution API. Designed as a modular, resilient data-retrieval engine for AI agents and environmental monitoring pipelines.

## Architecture & Structural Choices

This client is architected to move away from basic scripts toward products that employ enterprise software design principles:

* **Robust Environment Isolation:** Managed completely within an isolated Python 3.12 virtual sandbox to ensure zero global system contamination.
* **Encapsulated Pipeline:** Abstracts multi-stage API dependencies. A single human-readable city string is transparently processed through the Geocoding API to extract coordinates before querying the telemetry endpoints.
* **Strict Data Contracts:** Utilizes **Pydantic v2** models (`BaseModel`, `Field`, and aliases) to strictly enforce type safety. It catches API schema modifications instantly at the boundary layer before corrupt data can propagate downstream.
* **Domain-Driven Exception Hierarchy:** Replaces generic errors with a custom exception tree (`LocationNotFoundError`, `InvalidAPIKeyError`, `APIRequestError`) allowing calling systems or automation agents to execute targeted recovery routines.
* **Session Management:** Built on top of `requests.Session()` to leverage persistent TCP connections, minimizing handshake overhead during sequential telemetry sweeps.

## Installation

1. Clone the repository and navigate to the project root:
   ```bash
   git clone [https://github.com/YOUR_USERNAME/openweather-air-quality-client.git](https://github.com/YOUR_USERNAME/openweather-air-quality-client.git)
   cd openweather-air-quality-client
   ```
2. python3.12 -m venv weather.venv
    ```bash
    source weather.venv/bin/activate
   ```
3. Install dependencies
    ```bash
    python3 -m pip install python-dotenv requests pydantic

4. Create a .env file in the root directory and add your OpenWeather API key:
   ```bash
   OPENWEATHER_API_KEY=your_actual_api_key_here

## Usage
### Command Line Interface (CLI)
* The client includes a built-in CLI powered by argparse with automatic help menus:
    ```bash
    # View all available configuration flags
    python3 main.py --help

    # Fetch full chemical profile for a city
    python3 main.py --city Seattle --state WA --country US
<div align="center">
  <img src="CLI-output-Seattle.png" alt="Terminal CLI Output Screenshot" width="800">
</div>

#### Quick shorthand command
   ```bash
   python3 main.py -c Bellevue
   ```
### Program Package Integration
* Because the client is structured as a proper Python package utilizing an internal request abstraction layer, you can import and catch exceptions cleanly in external automation scripts:
    ```bash
    from src.openweather_client import AirPollutionClient, LocationNotFoundError, OpenWeatherError

    client = AirPollutionClient()

    try:
        report = client.get_pollution(city_name="Seattle", state_code="WA")
        print(f"Validated AQI: {report.list[0].main.aqi}")
        print(f"Ozone Level: {report.list[0].components.o3} µg/m³")
    except LocationNotFoundError:
        print("Handle invalid user location input gracefully.")
    except OpenWeatherError as e:
        print(f"System-level exception intercepted: {e}")

