import asyncio
import logging
import sys
import time

import httpx
from pydantic import BaseModel
from tenacity import (
    before_sleep_log,
    retry,
    retry_if_exception,
    stop_after_attempt,
    wait_exponential,
)

logger = logging.getLogger(__name__)

URL = "https://api.open-meteoo.com/v1/forecast"
CITIES = {
    "Riyadh": (24.71, 46.68),
    "Jeddah": (21.49, 39.19),
    "Dammam": (26.43, 50.10),
    "Abha": (18.22, 42.51),
    "Tabuk": (28.38, 36.57),
    "Medina": (24.47, 39.61),
    "Taif": (21.27, 40.42),
    "Hail": (27.52, 41.69),
    "Dubai": (25.20, 55.27),
    "Doha": (25.29, 51.53),
}


def worth_retrying(err: BaseException) -> bool:
    if isinstance(err, httpx.TransportError):
        return True
    return isinstance(err, httpx.HTTPStatusError) and err.response.status_code == 429


retry_network = retry(
    stop=stop_after_attempt(5),
    wait=wait_exponential(max=10),
    retry=retry_if_exception(worth_retrying),
    before_sleep=before_sleep_log(logger, logging.WARNING),
    reraise=True,
)


class Weather(BaseModel):
    temperature_2m: float
    wind_speed_10m: float


def query(latitude: float, longitude: float) -> dict[str, str | float]:
    return {
        "latitude": latitude,
        "longitude": longitude,
        "current": "temperature_2m,wind_speed_10m",
    }


@retry_network
def fetch_weather(client: httpx.Client, latitude: float, longitude: float) -> Weather:
    response = client.get(URL, params=query(latitude, longitude))
    response.raise_for_status()
    return Weather.model_validate(response.json()["current"])


@retry_network
async def fetch_weather_async(
    client: httpx.AsyncClient, latitude: float, longitude: float
) -> Weather:
    response = await client.get(URL, params=query(latitude, longitude))
    response.raise_for_status()
    return Weather.model_validate(response.json()["current"])


def fetch_one_by_one() -> list[Weather]:
    with httpx.Client(timeout=10) as client:
        return [fetch_weather(client, lat, lon) for lat, lon in CITIES.values()]


async def fetch_together() -> list[Weather]:
    async with httpx.AsyncClient(timeout=10) as client:
        tasks = [fetch_weather_async(client, lat, lon) for lat, lon in CITIES.values()]
        return await asyncio.gather(*tasks)


def main() -> None:
    start = time.perf_counter()
    fetch_one_by_one()
    slow = time.perf_counter() - start

    start = time.perf_counter()
    results = asyncio.run(fetch_together())
    fast = time.perf_counter() - start

    for city, weather in zip(CITIES, results):
        print(f"{city}: {weather.temperature_2m} C, wind {weather.wind_speed_10m} km/h")
    print(f"One by one: {slow:.2f} s. Together: {fast:.2f} s.")


if __name__ == "__main__":
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(name)s %(message)s",
    )
    logging.getLogger("httpx").setLevel(logging.WARNING)
    try:
        main()
    except httpx.HTTPError as err:
        logger.error("Could not get the weather: %s", err)
        sys.exit(1)
