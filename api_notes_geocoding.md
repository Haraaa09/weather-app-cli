# Open-Meteo Geocoding API Notes

## Base URL

```
https://geocoding-api.open-meteo.com
```

---

## Geocoding Endpoint

```
GET /v1/search
```

Full URL:

```
https://geocoding-api.open-meteo.com/v1/search
```

Purpose:

Convert a city name into geographic coordinates.

```
City Name
    |
    v
Latitude + Longitude
```

These coordinates are used by the Forecast API.

---

# Parameters

## Required Parameters

| Parameter | Type   | Description              |
| --------- | ------ | ------------------------ |
| name      | string | Name of city or location |

Example:

```
name=manila
```

---

## Optional Parameters

| Parameter   | Type    | Description                    |
| ----------- | ------- | ------------------------------ |
| count       | integer | Number of results returned     |
| countryCode | string  | Filter results by country code |
| language    | string  | Language of returned names     |
| format      | string  | Response format                |

Example:

```
name=quezon city
count=1
countryCode=PH
```

---

# Python Request Example

```python
import requests

url = "https://geocoding-api.open-meteo.com/v1/search"

params = {
    "name": "Quezon City",
    "count": 1,
    "countryCode": "PH"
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

Request:

```
GET https://geocoding-api.open-meteo.com/v1/search?name=quezon city&count=1
```

Response:

```json
{
    "results": [
        {
            "id": 1692192,
            "name": "Quezon City",
            "latitude": 14.6488,
            "longitude": 121.0509,
            "elevation": 49.0,
            "country_code": "PH",
            "timezone": "Asia/Manila",
            "population": 3084270,
            "country": "Philippines",
            "admin1": "National Capital Region",
            "admin2": "Eastern Manila District",
            "admin3": "Quezon City"
        }
    ],
    "generationtime_ms": 0.3502369
}
```

---

# Important Response Fields

For Weather App:

| Field        | Usage                    |
| ------------ | ------------------------ |
| name         | Display city name        |
| latitude     | Send to Forecast API     |
| longitude    | Send to Forecast API     |
| timezone     | Display local time       |
| country      | Display country          |
| country_code | Country filtering        |
| population   | Optional ranking/display |

---

# No Result Response

Example:

Searching:

```
name=abcdef12345
```

Response:

```json
{
    "generationtime_ms": 0.123
}
```

The `results` field is missing.

Application handling:

```python
if "results" not in data:
    print("Location not found")
```

---

# Error Responses

## Missing required parameter

Example:

```json
{
    "error": true,
    "reason": "No value found at path 'name'"
}
```

Cause:

Missing:

```
name
```

---

# Project Usage Flow

Weather App flow:

```
User enters city
        |
        v
Geocoding API
        |
        v
latitude + longitude
        |
        v
Forecast API
        |
        v
Display weather
```
