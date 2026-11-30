

from ridelog.stats import pace_min_per_km


def test_pace_min_per_km() -> None:
    assert pace_min_per_km(10, 50) == 5.0
