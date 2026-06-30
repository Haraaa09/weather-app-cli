import requests
import logging
from requests.exceptions import Timeout, HTTPError, RequestException
from config import GEOCODING_URL, TIMEOUT
from exceptions import GeocodingError


logger = logging.getLogger(__name__)

def geocode_location(location):
    params = {
        "name": location,
        "count": 1
    }
    try:
        response = requests.get(GEOCODING_URL, params=params, timeout=TIMEOUT)
        response.raise_for_status()

        logger.info("Geocoding API request successful for location: %s", location)
        return response.json()
    
    except Timeout as e:
        logger.error("Geocoding API request timed out", exc_info=True)
        raise GeocodingError("Geocoding API request timed out") from e

    except HTTPError as e:
        logger.error("Geocoding API returned HTTP %s", e.response.status_code, exc_info=True)
        raise GeocodingError(f"Geocoding API returned HTTP {e.response.status_code}") from e

    except RequestException as e:
        logger.error("Unable to reach geocoding service", exc_info=True)
        raise GeocodingError("Unable to reach geocoding service") from e
