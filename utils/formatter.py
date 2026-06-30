from models.weather import Weather
from utils.weather_code import get_weather_description
from datetime import datetime

def view_weather(weather: Weather, settings: dict) -> None:
    if not weather:
        print("\nNo weather data available.")
        return

    print("================================")
    print(f"{weather.location.name}, {weather.location.country}")
    print(f"Timezone: {weather.timezone.timezone} ({weather.timezone.timezone_abbreviation})")
    print("================================")

    print(f"\nCurrent weather: {get_weather_description(weather.current.weather_code)}\n")
    status = "Day" if weather.current.is_day else "Night"
    temp_unit = weather.units.temperature_unit
    wind_unit = weather.units.wind_speed_unit
    
    print(f"Temperature: {weather.current.temperature}{temp_unit}")
    print(f"Feels like: {weather.current.apparent_temp}{temp_unit}")
    print(f"Condition: {status}")
    print(f"Wind Speed: {weather.current.wind_speed} {wind_unit}")
    print(f"Humidity: {weather.current.humidity}%")

    forecast_days = settings.get('forecast_days')
    print(f"\n{settings.get('forecast_days')}-Day{'s' if forecast_days != 1 else ''} Forecast:")
    for day in weather.daily_forecast:
        date = datetime.strptime(day.date, "%Y-%m-%d")
        print(f"\n{date.strftime("%a %m-%d")}: {get_weather_description(day.weather_code)}")
        print(f"Day Temperature: {day.max_temp}{temp_unit}")
        print(f"Night Temperature: {day.min_temp}{temp_unit}")
        print(f"Rain chance: {day.rain_prob}%")

def show_menu(options, title=None):
    if not options:
        return
    if title:
        print(f"========== {title} ==========\n")
    for key, value in options.items():
        print(f"{key}. {value}")