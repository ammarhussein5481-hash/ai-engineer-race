import httpx
from pydantic import BaseModel

URL = "https://api.open-meteo.com/v1/forecast"


class Weather(BaseModel):
    temperature_2m: float
    wind_speed_10m: float
    relative_humidity_2m: float

def fetch_weather(latitude: float, longitude: float) -> Weather:
    params: dict[str, str | float] = {
        "latitude": latitude,
        "longitude": longitude,
        "current": "temperature_2m,wind_speed_10m,relative_humidity_2m",
    }
    response = httpx.get(URL, params=params, timeout=10)
    response.raise_for_status()
    return Weather.model_validate(response.json()["current"])


def main() -> None:
    weather = fetch_weather(24.71, 46.68)
    print(f"Riyadh now: {weather.temperature_2m} C, wind {weather.wind_speed_10m} km/h, humidity {weather.relative_humidity_2m}%")


if __name__ == "__main__":
    main()

