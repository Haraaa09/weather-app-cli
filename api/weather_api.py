import requests
import logging
from requests.exceptions import Timeout, HTTPError, RequestException
from config import WEATHER_API_URL, TIMEOUT
from defaults import CURRENT_WEATHER_FIELDS, DAILY_FORECAST_FIELDS
from exceptions import WeatherAPIError


logger = logging.getLogger(__name__)

def get_weather(latitude, longitude, city, settings):
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": CURRENT_WEATHER_FIELDS,
        "daily": DAILY_FORECAST_FIELDS,
        "timezone": settings.get("timezone", "auto")
    }
    if settings.get("temperature_unit") != "celsius":
        params["temperature_unit"] = settings["temperature_unit"]

    if settings.get("wind_speed_unit") != "kmh":
        params["wind_speed_unit"] = settings["wind_speed_unit"]

    if settings.get("forecast_days") != 7:
        params["forecast_days"] = settings["forecast_days"]


    try:
        response = requests.get(WEATHER_API_URL, params=params, timeout=TIMEOUT)
        response.raise_for_status()

        logger.info("Weather API request successful for city: %s", city)
        return response.json()
    
    except Timeout as e:
        logger.error("Weather API request timed out", exc_info=True)
        raise WeatherAPIError("Weather API request timed out") from e

    except HTTPError as e:
        logger.error("Weather API returned HTTP %s", e.response.status_code, exc_info=True)
        raise WeatherAPIError(f"Weather API returned HTTP {e.response.status_code}") from e

    except RequestException as e:
        logger.error("Unable to reach weather API service", exc_info=True)
        raise WeatherAPIError("Unable to reach weather API service") from e
