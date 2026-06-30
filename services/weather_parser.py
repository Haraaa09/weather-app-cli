import exceptions
from defaults import REQUIRED_WEATHER_KEYS, REQUIRED_CURRENT_KEYS, REQUIRED_DAILY_KEYS
from models.location import Location
from models.weather import Weather, CurrentWeather, ForecastDay, WeatherUnits, Timezone

def parse_weather_data(weather_data: dict, location: Location) -> Weather:

    validate_weather_data(weather_data)

    units = parse_weather_units(weather_data.get("current_units"))
    timezone = parse_timezone(weather_data)
    current = parse_current(weather_data.get("current"))
    forecast_days = parse_forecast_days(weather_data.get("daily"))

    return Weather(
        units = units,
        timezone = timezone,
        location = location,
        current = current,
        daily_forecast = forecast_days
    )

def parse_weather_units(units_data: dict | None) -> WeatherUnits:
    if not units_data:
        return WeatherUnits(
            temperature_unit = "°C",
            wind_speed_unit = "km/h"
        )
    return WeatherUnits(
        temperature_unit = units_data.get("temperature_2m", "°C"),
        wind_speed_unit = units_data.get("wind_speed_10m", "km/h")
    )

def parse_timezone(weather_data: dict) -> Timezone:
    return Timezone(
        timezone = weather_data.get("timezone", "Unknown"),
        timezone_abbreviation = weather_data.get("timezone_abbreviation", "")
    )

def parse_current(current_data: dict) -> CurrentWeather:
    return CurrentWeather(
        temperature = current_data.get("temperature_2m"),
        apparent_temp = current_data.get("apparent_temperature"),
        humidity = current_data.get("relative_humidity_2m"),
        wind_speed = current_data.get("wind_speed_10m"),
        weather_code = current_data.get("weather_code"),
        is_day = bool(current_data.get("is_day"))
    )

def parse_forecast_days(forecast_days_data: dict) -> list[ForecastDay]:
    return [
        ForecastDay(
            date = date,
            min_temp = min_temp,
            max_temp = max_temp,
            rain_prob = rain_prob,
            weather_code = code
        )
        for date, min_temp, max_temp, rain_prob, code in zip(
            forecast_days_data.get("time"),
            forecast_days_data.get("temperature_2m_min"),
            forecast_days_data.get("temperature_2m_max"),
            forecast_days_data.get("precipitation_probability_mean"),
            forecast_days_data.get("weather_code")
        )
    ]

def validate_weather_data(weather_data: dict) -> None:
    if weather_data.get("error"):
        raise exceptions.WeatherAPIError(weather_data.get(
            "reason", "Unknown error from weather API"
        ))
    for key in REQUIRED_WEATHER_KEYS:
        if key not in weather_data:
            raise exceptions.WeatherAPIError(f"Missing key '{key}' in weather data")
        
    current_data = weather_data.get("current")
    validate_current_weather(current_data)

    daily_data = weather_data.get("daily")
    validate_daily_weather(daily_data)
    validate_daily_types(daily_data)
    validate_daily_lengths(daily_data)
        
def validate_current_weather(current_data: dict) -> None:
    for key in REQUIRED_CURRENT_KEYS:
        if key not in current_data:
            raise exceptions.WeatherAPIError(f"Missing key '{key}' in current weather data")
        
def validate_daily_weather(daily_data: dict) -> None:
    for key in REQUIRED_DAILY_KEYS:
        if key not in daily_data:
            raise exceptions.WeatherAPIError(f"Missing key '{key}' in daily weather data")
        
def validate_daily_types(daily_data: dict) -> None:
    for key in REQUIRED_DAILY_KEYS:
        if not isinstance(daily_data[key], list):
            raise exceptions.WeatherAPIError(
                f"Daily field '{key}' is not a list"
            )
        
def validate_daily_lengths(daily_data: dict) -> None:
    lengths_set = {len(daily_data[key]) for key in REQUIRED_DAILY_KEYS}
    if len(lengths_set) != 1:
        raise exceptions.WeatherAPIError("Daily forecast data length mismatch")
