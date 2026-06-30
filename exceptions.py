class WeatherAppError(Exception):
    pass

class WeatherAPIError(WeatherAppError):
    """Raised when an external weather API request fails."""
    pass


class GeocodingError(WeatherAppError):
    """Raised when geocoding request fails."""
    pass


class CityNotFoundError(WeatherAppError):
    """Raised when a city cannot be found."""
    pass

