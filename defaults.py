CURRENT_WEATHER_FIELDS = [
    "temperature_2m",
    "relative_humidity_2m",
    "apparent_temperature",
    "wind_speed_10m",
    "weather_code",
    "is_day"
]

DAILY_FORECAST_FIELDS = [
    "temperature_2m_min",
    "temperature_2m_max",
    "precipitation_probability_mean",
    "weather_code"
]

DEFAULT_SETTINGS = {
    "timezone": "auto",
    "wind_speed_unit": "kmh",
	"temperature_unit": "celsius",
	"precipitation_unit": "mm",
    "forecast_days": 7
}

VALID_WIND_SPEED_UNITS = [
    "kmh",
    "mph",
    "ms",
    "kn"
]

VALID_TEMPERATURE_UNITS = [
    "celsius",
    "fahrenheit"
]

REQUIRED_WEATHER_KEYS = [
    "current", 
    "daily",
    "timezone"
]

REQUIRED_CURRENT_KEYS = [
    "temperature_2m",
    "relative_humidity_2m",
    "apparent_temperature",
    "wind_speed_10m",
    "weather_code",
    "is_day"
]

REQUIRED_DAILY_KEYS = [
    "time",
    "temperature_2m_min",
    "temperature_2m_max",
    "precipitation_probability_mean",
    "weather_code"
]