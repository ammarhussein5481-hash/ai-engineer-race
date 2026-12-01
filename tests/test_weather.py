from ridelog.weather import Weather


def test_weather_reads_the_current_section() -> None:
    reply = {"time": "2026-12-01T10:15", "temperature_2m": 27.7, "wind_speed_10m": 11.7, "relative_humidity_2m": 40.0}
    weather = Weather.model_validate(reply)
    assert weather.temperature_2m == 27.7
    assert weather.wind_speed_10m == 11.7
    assert weather.relative_humidity_2m == 40.0

