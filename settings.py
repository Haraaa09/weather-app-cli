import json
import logging
from defaults import DEFAULT_SETTINGS, VALID_TEMPERATURE_UNITS, VALID_WIND_SPEED_UNITS


logger = logging.getLogger(__name__)

def load_settings():
    try:
        with open('settings.json', 'r') as f:
            settings = json.load(f)

    except FileNotFoundError:
        logger.info("No settings file found. Creating default settings.")
        settings, _ = reset_settings()
        return settings

    except json.JSONDecodeError:
        logger.warning("Settings file is corrupted. Resetting to default settings.")
        settings, _ = reset_settings()
        return settings

    if not validate_settings(settings):
        logger.warning("Loaded settings are invalid. Resetting to default settings.")
        settings, _ = reset_settings()
        
    return settings

def save_settings(settings):
    try:
        with open('settings.json', 'w') as f:
            json.dump(settings, f, indent=4)
            return True
    except Exception:
        logger.exception("Error saving settings")
        return False

def reset_settings():
    settings = DEFAULT_SETTINGS.copy()
    success = save_settings(settings)
    return settings, success

def validate_settings(settings):
    if settings.get("wind_speed_unit") not in VALID_WIND_SPEED_UNITS:
        return False
    if settings.get("temperature_unit") not in VALID_TEMPERATURE_UNITS:
        return False
    if not 1 <= settings.get("forecast_days", 7) <= 16:
        return False
    return True
