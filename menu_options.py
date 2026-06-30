MAIN_MENU_OPTIONS = {
    "1": "Search City",
    "2": "Change Settings",
    "0": "Exit"
}

WIND_SPEED_UNIT_OPTIONS = {
    "1": "Kilometers per hour (km/h)",
    "2": "Miles per hour (mph)",
    "3": "Meters per second (m/s)",
    "4": "Knots",
    "0": "Back to Settings Menu"
}

TEMPERATURE_UNIT_OPTIONS = {
    "1": "Celsius",
    "2": "Fahrenheit",
    "0": "Back to Settings Menu"
}

def generate_settings_menu(settings):
    return {
        "1": f"Change Wind Speed Unit (Current: {settings.get('wind_speed_unit', 'kmh')})",
        "2": f"Change Temperature Unit (Current: {settings.get('temperature_unit', 'celsius')})",
        "3": f"Change Forecast Days (Current: {settings.get('forecast_days', 7)})",
        "4": "Reset to Default Settings",
        "0": "Back to Main Menu"
    }