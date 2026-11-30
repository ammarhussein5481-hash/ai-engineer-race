import pytest
from pydantic import ValidationError

from ridelog.models import Ride
from ridelog.stats import speed_kmh


def test_speed() -> None:
    assert speed_kmh(40, 120) == 20.0


def test_negative_distance_is_rejected() -> None:
    with pytest.raises(ValidationError):
        Ride.model_validate(
            {"day": "2026-11-01", "km": -5, "minutes": 60, "elevation_m": 0}
        )
