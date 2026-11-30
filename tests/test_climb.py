from ridelog.stats import climb_per_km


def test_climb_per_km() -> None:
    assert climb_per_km(100, 10) == 10.0
