# Open-Meteo API Notes

## Base URL

```
https://api.open-meteo.com
```

## Forecast Endpoint

```
GET /v1/forecast
```

Full URL:

```
https://api.open-meteo.com/v1/forecast
```

---

# Parameters

## Required Parameters

| Parameter | Description          |
| --------- | -------------------- |
| latitude  | Latitude coordinate  |
| longitude | Longitude coordinate |

Example:

```
latitude=52.52
longitude=13.41
```

---

## Optional Parameters

| Parameter  | Description               |
| ---------- | ------------------------- |
| elevation  | Elevation in meters       |
| timezone   | Timezone                  |
| start_date | Forecast start date       |
| end_date   | Forecast end date         |
| current    | Current weather variables |
| hourly     | Hourly forecast variables |
| daily      | Daily forecast variables  |

---

# Example Coordinates

Berlin:

```
52.52, 13.41
```

Frankfurt:

```
50.12, 8.68
```

Hamburg:

```
53.55, 9.99
```

---

# Timezone Example

Request:

```
52.52,13.41,,Europe/Berlin
```

---

# Elevation Example

Request:

```
52.52,13.41,2500
```

---

# Python Request Example

```python
import requests

url = "https://api.open-meteo.com/v1/forecast"

params = {
    "latitude": 14.6,
    "longitude": 120.1,
    "hourly": [
        "temperature_2m",
        "relative_humidity_2m",
        "precipitation"
    ],
    "timezone": "Asia/Tokyo",
}

response = requests.get(
    url,
    params=params,
    timeout=10
)

data = response.json()
```

---

# Successful Response Example

```json
{
    "latitude": 52.52,
    "longitude": 13.419,
    "elevation": 44.812,
    "timezone": "Europe/Berlin",

    "hourly": {
        "time": [
            "2022-07-01T00:00",
            "2022-07-01T01:00"
        ],
        "temperature_2m": [
            13,
            12.7
        ]
    },

    "hourly_units": {
        "temperature_2m": "°C"
    }
}
```

---

# Important Weather Variables

## Temperature

```
temperature_2m
```

Unit:

```
°C / °F
```

Description:

Air temperature at 2 meters above ground.

---

## Humidity

```
relative_humidity_2m
```

Unit:

```
%
```

---

## Feels Like Temperature

```
apparent_temperature
```

Combines:

* temperature
* humidity
* wind chill
* solar radiation

---

## Wind

```
wind_speed_10m
```

Unit:

```
km/h
```

---

## Rain

```
precipitation
```

Unit:

```
mm
```

---

## Weather Condition

```
weather_code
```

Uses WMO weather interpretation codes.

---

# Weather Code Mapping

| Code     | Description                           |
| -------- | ------------------------------------- |
| 0        | Clear sky                             |
| 1,2,3    | Mainly clear, partly cloudy, overcast |
| 45,48    | Fog                                   |
| 51,53,55 | Drizzle                               |
| 61,63,65 | Rain                                  |
| 71,73,75 | Snow                                  |
| 80,81,82 | Rain showers                          |
| 95       | Thunderstorm                          |
| 96,99    | Thunderstorm with hail                |

---

# Error Responses

## Invalid latitude/longitude type

Example:

```json
{
    "reason": "Cannot initialize Float from invalid String value",
    "error": true
}
```

Cause:

```
latitude="hello"
```

---

## Out of range coordinates

Example:

```json
{
    "reason": "Latitude must be in range of -90 to 90",
    "error": true
}
```

Cause:

```
latitude=5000
```

---

## Missing required parameters

Example:

```json
{
    "error": true,
    "reason": "Parameter 'latitude' and 'longitude' must have the same number of elements"
}
```

Cause:

Missing:

```
latitude
longitude
```

---

# Project Relevant Fields

For Weather App V1:

Current weather:

```
temperature_2m
apparent_temperature
relative_humidity_2m
weather_code
wind_speed_10m
is_day
```

Forecast:

```
daily
temperature_2m_max
temperature_2m_min
weather_code
precipitation_probability
```
