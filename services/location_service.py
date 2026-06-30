import logging
from api.geocoding_api import geocode_location
from exceptions import CityNotFoundError
from models.location import Location


logger = logging.getLogger(__name__)

def find_location(city: str) -> Location:

    data = geocode_location(city)

    if not data.get("results"):
        logger.error(f"Cannot find city location: {city}")
        raise CityNotFoundError(f"Cannot find city location: {city}")

    result = data["results"][0]

    return Location(
        name=result["name"],
        latitude=result["latitude"],
        longitude=result["longitude"],
        country=result["country"],
        timezone=result["timezone"]
    )