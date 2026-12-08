import httpx
import pytest

from ridelog.weather import Weather, fetch_weather

seen: list[httpx.Request] = []


def good(request: httpx.Request) -> httpx.Response:
    current = {"temperature_2m": 30.5, "wind_speed_10m": 12.0}
    return httpx.Response(200, json={"current": current})


def broken(request: httpx.Request) -> httpx.Response:
    return httpx.Response(500)


def not_found(request: httpx.Request) -> httpx.Response:
    return httpx.Response(404)


def recording(request: httpx.Request) -> httpx.Response:
    seen.append(request)
    current = {"temperature_2m": 30.5, "wind_speed_10m": 12.0}
    return httpx.Response(200, json={"current": current})


def test_weather_reads_the_current_section() -> None:
    reply = {"time": "2026-12-01T10:15", "temperature_2m": 27.7, "wind_speed_10m": 11.7}
    weather = Weather.model_validate(reply)
    assert weather.temperature_2m == 27.7
    assert weather.wind_speed_10m == 11.7


def test_fetch_weather_reads_the_reply() -> None:
    client = httpx.Client(transport=httpx.MockTransport(good))
    weather = fetch_weather(client, 24.71, 46.68)
    assert weather == Weather(temperature_2m=30.5, wind_speed_10m=12.0)


def test_fetch_weather_raises_on_server_error() -> None:
    client = httpx.Client(transport=httpx.MockTransport(broken))
    with pytest.raises(httpx.HTTPStatusError):
        fetch_weather(client, 24.71, 46.68)


def test_fetch_weather_raises_on_not_found() -> None:
    client = httpx.Client(transport=httpx.MockTransport(not_found))
    with pytest.raises(httpx.HTTPStatusError):
        fetch_weather(client, 24.71, 46.68)


def test_fetch_weather_asks_for_the_right_place() -> None:
    seen.clear()
    client = httpx.Client(transport=httpx.MockTransport(recording))
    fetch_weather(client, 24.71, 46.68)
    request = seen[0]
    assert request.url.params["latitude"] == "24.71"
    assert request.url.params["longitude"] == "46.68"
