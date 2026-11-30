from pathlib import Path

import pytest
from pydantic import ValidationError

from ridelog.errors import RideLogError
from ridelog.loader import load_rides
from ridelog.models import Ride
from ridelog.stats import ride_label, speed_kmh


def test_speed() -> None:
    assert speed_kmh(40, 120) == 20.0


def test_negative_distance_is_rejected() -> None:
    with pytest.raises(ValidationError):
        Ride.model_validate(
            {"day": "2026-11-01", "km": -5, "minutes": 60, "elevation_m": 0}
        )


def test_missing_file() -> None:
    with pytest.raises(RideLogError):
        load_rides(Path("no-such-file.csv"))


def test_bad_row_names_the_line(tmp_path: Path) -> None:
    bad = tmp_path / "bad.csv"
    bad.write_text("day,km,minutes,elevation_m\n2026-11-01,-5,60,0\n")
    with pytest.raises(RideLogError, match="line 2"):
        load_rides(bad)

def test_labels() -> None:
    assert ride_label(18.0) == "easy"
    assert ride_label(25.0) == "steady"
    assert ride_label(30.0) == "hard"
    
def test_ride_over_24_hours_is_rejected() -> None:
    with pytest.raises(ValidationError):
        Ride.model_validate(
            {"day": "2026-11-01", "km": 50, "minutes": 2000, "elevation_m": 0}
        )