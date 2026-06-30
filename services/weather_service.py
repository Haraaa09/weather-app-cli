import logging
from services.location_service import find_location
from services.weather_parser import parse_weather_data
from models.weather import Weather
from api.weather_api import get_weather


logger = logging.getLogger(__name__)

def get_city_weather(city: str, settings: dict) -> Weather:
    logger.info("Fetching weather for city: %s", city)
    location = find_location(city)
    weather_data = get_weather(location.latitude, location.longitude, city, settings)

    return parse_weather_data(weather_data, location)
    
    