import exceptions
import menu_options
import logging
from logging_config import setup_logging
from settings import load_settings, save_settings, reset_settings
from utils.terminal import clear_screen
from services.weather_service import get_city_weather
from utils.formatter import view_weather, show_menu


setup_logging()
logger = logging.getLogger(__name__)

def main():
    message = ""
    while True:
        clear_screen()
        show_menu(menu_options.MAIN_MENU_OPTIONS, "Main Menu")

        if message:
            print(message)
            message = ""

        choice = input("\nSelect an option: ")

        if choice == '1':
            city = input("\nEnter a city name (or '0' to go back): ")

            if city == '0':
                continue

            try:
                settings = load_settings()
                weather = get_city_weather(city, settings)
                
                clear_screen()
                view_weather(weather, settings)
                input("\nPress Enter to return to the main menu...")

            except exceptions.WeatherAppError as e:
                logger.error("Weather request failed for city: %s | %s", city, e)
                message = f"\nError: {str(e)}. Please try again."

        elif choice == '2':
            try:
                settings_menu()
            except exceptions.WeatherAppError:
                logger.exception("Unexpected error occurred in settings menu")
                message = "\nAn unexpected error occurred in the settings menu. Please try again."

        elif choice == '0':
            break

        else:
            message = "\nInvalid option. Please try again."

def settings_menu():
    settings = load_settings()
    message = ""
    while True:
        clear_screen()
        show_menu(menu_options.generate_settings_menu(settings), "Settings")

        if message:
            print(message)
            message = ""

        choice = input("\nSelect an option: ")
        if choice in ('1', '2'):
            settings, message = change_setting_menu(choice, settings)

        elif choice == '3':
            settings, message = set_forecast_days(settings)

        elif choice == '4':
            settings, success = reset_settings()

            if success:
                logger.info("Settings reset to default values")
                message = "\nSettings have been reset to default."
            else:
                message = "\nFailed to reset settings."

        elif choice == '0':
            return
        
        else:
            message = "\nInvalid option. Please try again."

def set_forecast_days(settings):
    message = ""
    while True:
        clear_screen()
        print("======== Forecast Days =========")

        if message:
            print(message)
            message = ""
        
        try:
            forecast_days = int(input("\nEnter the number of forecast days (1-16): "))
        except ValueError:
            message = "\nInvalid input. Please enter a whole number."
            continue

        if not 1 <= forecast_days <= 16:
            message = "\nInvalid range. Please enter a value between 1 and 16."
            continue

        settings['forecast_days'] = forecast_days

        if save_settings(settings):
            message = f"\nForecast duration updated to {forecast_days} day{'s' if forecast_days != 1 else ''}."
        else:
            message = "\nFailed to save settings."
            settings = load_settings()
        break

    return settings, message

def change_setting_menu(option, settings):
    message = ""
    if option == '1':
        while True:
            clear_screen()
            show_menu(menu_options.WIND_SPEED_UNIT_OPTIONS, "Change Wind Speed Unit")

            if message:
                print(message)
                message = ""

            choice = input("\nEnter your choice: ")
            if choice not in menu_options.WIND_SPEED_UNIT_OPTIONS:
                message = "\nInvalid option. Please try again."
                continue

            if choice == '1':
                settings['wind_speed_unit'] = 'kmh'
            elif choice == '2':
                settings['wind_speed_unit'] = 'mph'
            elif choice == '3':
                settings['wind_speed_unit'] = 'ms'
            elif choice == '4':
                settings['wind_speed_unit'] = 'kn'
            elif choice == '0':
                break

            if save_settings(settings):
                message = f"\nWind speed unit changed to {menu_options.WIND_SPEED_UNIT_OPTIONS[choice]}."
            else:
                message = "\nFailed to save settings."
                settings = load_settings()
            break

    elif option == '2':
        while True:
            clear_screen()
            show_menu(menu_options.TEMPERATURE_UNIT_OPTIONS, "Change Temperature Unit")

            if message:
                print(message)
                message = ""

            choice = input("\nEnter your choice: ")
            if choice not in menu_options.TEMPERATURE_UNIT_OPTIONS:
                message = "\nInvalid option. Please try again."
                continue

            if choice == '1':
                settings['temperature_unit'] = 'celsius'
            elif choice == '2':
                settings['temperature_unit'] = 'fahrenheit'
            elif choice == '0':
                break
            
            if save_settings(settings):
                message = f"\nTemperature unit changed to {menu_options.TEMPERATURE_UNIT_OPTIONS[choice]}."
            else:
                message = "\nFailed to save settings."
                settings = load_settings()
            break

    return settings, message

if __name__ == "__main__":
    main()

        