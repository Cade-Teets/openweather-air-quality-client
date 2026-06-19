class OpenWeatherError(Exception):
    """Base exception for all OpenWeather client errors."""
    pass

class LocationNotFoundError(OpenWeatherError):
    """Raised when the geocoding API returns an empty list."""
    pass

class InvalidAPIKeyError(OpenWeatherError):
    """Raised when the API key is invalid or unauthorized (HTTP 401)."""
    pass

class APIRequestError(OpenWeatherError):
    """Raised for all other non-200 HTTP status codes (e.g., 429, 500)."""
    pass