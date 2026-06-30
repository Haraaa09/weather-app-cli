# Weather App CLI

A command-line weather application built with Python that integrates with the Open-Meteo Weather API and Geocoding API.

The application allows users to search weather information by city name, view current conditions, check multi-day forecasts, and customize display settings such as temperature units, wind speed units, and forecast duration.

The project focuses on clean architecture, API integration, error handling, data validation, configuration management, and logging.

---

# Features

## Weather Search

- Search weather information by city name
- Automatic location lookup using Open-Meteo Geocoding API
- Displays:
  - Current weather condition
  - Temperature
  - Feels-like temperature
  - Humidity
  - Wind speed
  - Day/night status
  - Timezone
  - Forecast information

---

## Forecast Customization

Users can customize forecast duration.

Supported range:

- 1-16 days

---

## Unit Settings

Users can customize:

### Temperature Units

- Celsius
- Fahrenheit

### Wind Speed Units

- km/h
- mph
- m/s
- Knots

Settings are automatically saved locally using JSON persistence.

---

## Error Handling

The application uses custom exceptions to handle:

- API connection failures
- Timeout errors
- Invalid API responses
- City not found errors
- Corrupted settings files

---

## Logging System

The application uses Python's built-in `logging` module.

Logs include:

- Successful API requests
- API failures
- Unexpected exceptions
- Settings errors

Example:

```text
2026-06-28 20:09:36 | ERROR | api.geocoding_api | Geocoding API request timed out
```

---

# Screenshots

## Main Menu

![Main Menu](screenshots/main-menu.png)

## Weather Information

![Weather Display](screenshots/weather-display.png)

## Settings Menu

![Settings Menu](screenshots/settings-menu.png)

## Fahrenheit Setting

![Fahrenheit Setting](screenshots/fahrenheit-setting.png)

## Custom Forecast

![Custom Forecast](screenshots/custom-forecast.png)

## Error Handling

![Error Handling](screenshots/error-handling.png)

---

# Architecture

The project follows a layered architecture.

```
weather-app/

├── api/
│   ├── geocoding_api.py
│   └── weather_api.py
│
├── models/
│   ├── location.py
│   └── weather.py
│
├── services/
│   ├── location_service.py
│   ├── weather_service.py
│   └── weather_parser.py
│
├── utils/
│   ├── formatter.py
│   ├── terminal.py
│   └── weather_code.py
│
├── api-notes/
│   ├── api_notes_geocoding.md
│   └── api_notes_open_meteo.md
│
├── config.py
├── defaults.py
├── exceptions.py
├── logging_config.py
├── menu_options.py
├── settings.py
├── settings.json
└── main.py
```

---

# Layer Responsibilities

## API Layer

Responsible for communicating with external APIs.

Responsibilities:

- Sending HTTP requests
- Handling request failures
- Returning raw JSON responses

Files:

```
api/
```

---

## Service Layer

Contains application logic and coordinates data flow.

Responsibilities:

- Finding city locations
- Connecting geocoding and weather requests
- Managing application workflow

Files:

```
services/
```

---

## Parser Layer

Transforms raw API JSON responses into application models.

Responsibilities:

- Validate API response structure
- Extract required fields
- Convert dictionaries into dataclass objects

---

## Model Layer

Contains application data structures using Python dataclasses.

Examples:

```
Weather
CurrentWeather
ForecastDay
Location
```

Models provide cleaner data handling and easier debugging.

---

## Utility Layer

Contains reusable helper functions.

Examples:

- Terminal clearing
- Weather code conversion
- Output formatting

---

# Tech Stack

## Language

- Python 3.x

## Libraries

Built-in:

- json
- logging
- pathlib
- dataclasses
- datetime

External:

- requests

---

# APIs Used

## Open-Meteo Weather API

Provides:

- Current weather
- Daily forecast
- Weather variables
- Unit conversion

Documentation:

<https://open-meteo.com/en/docs>

---

## Open-Meteo Geocoding API

Provides:

- City search
- Latitude and longitude lookup
- Timezone information

Documentation:

<https://open-meteo.com/en/docs/geocoding-api>

---

# Installation

Clone the repository:

```bash
git clone https://github.com/Haraaa09/weather-app-cli.git
```

Navigate into the project:

```bash
cd weather-app
```

Create virtual environment:

```bash
python -m venv .venv
```

Activate virtual environment.

Windows:

```bash
.venv\Scripts\activate
```

Linux/macOS:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

# Running the Application

Run:

```bash
python main.py
```

---


# Running the Application

Run:

python main.py

---

# Usage

## Search Weather

1. Select:

```
1. Search City
```

2. Enter a city name:

Example:

```
Manila
```

3. Weather information will be displayed.

---

## Change Settings

Select:

```
2. Change Settings
```

Available options:

```
1. Change Wind Speed Unit
2. Change Temperature Unit
3. Change Forecast Days
4. Reset Settings
```

Settings are saved automatically:

```
settings.json
```

---

# Configuration

Global configuration is stored in:

```
config.py
```

Contains:

- API URLs
- Request timeout
- Default timezone behavior

Example:

```python
TIMEOUT = 10
TIMEZONE = "auto"
```

---

# Settings Persistence

User preferences are stored in:

```
settings.json
```

Example:

```json
{
    "timezone": "auto",
    "wind_speed_unit": "kmh",
    "temperature_unit": "celsius",
    "precipitation_unit": "mm",
    "forecast_days": 7
}
```

If the settings file is missing or corrupted, the application automatically restores default settings.

---

# Error Handling

The application uses a custom exception hierarchy.

```
WeatherAppError
│
├── WeatherAPIError
│
├── GeocodingError
│
└── CityNotFoundError
```

Error flow:

```
API Layer
    |
    raises custom exception
    |
Service Layer
    |
    propagates error
    |
Main Application
    |
Displays user-friendly message
```

---

# Data Validation

API responses are validated before being converted into models.

Validation includes:

- Required keys exist
- Current weather fields exist
- Daily forecast fields exist
- Forecast list lengths match
- API response structure is valid

This prevents unexpected API changes from breaking the application.

---

# Future Improvements

Possible improvements:

- Add weather caching
- Add API retry mechanism
- Add colored terminal output
- Add automated tests
- Add command-line arguments
- Add multiple city comparison
- Add weather alerts
- Package application for installation

---

# Learning Goals

This project demonstrates:

- REST API integration
- HTTP request handling
- JSON parsing
- Layered application architecture
- Dataclass modeling
- Configuration management
- Persistent settings
- Exception handling
- Logging practices
- CLI application design

---

# Author

Built as part of a Python portfolio project roadmap.