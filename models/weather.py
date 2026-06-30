from dataclasses import dataclass
from models.location import Location


@dataclass
class WeatherUnits:
    temperature_unit: str
    wind_speed_unit: str

@dataclass
class CurrentWeather:
    temperature: float
    apparent_temp: float
    humidity: float
    wind_speed: float
    weather_code: int
    is_day: bool

@dataclass
class ForecastDay:
    date: str
    min_temp: float
    max_temp: float
    rain_prob: float
    weather_code: int

@dataclass
class Timezone:
    timezone: str
    timezone_abbreviation: str

@dataclass
class Weather:
    units: WeatherUnits
    location: Location
    timezone: Timezone
    current: CurrentWeather
    daily_forecast: list[ForecastDay]