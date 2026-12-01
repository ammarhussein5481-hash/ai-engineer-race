from datetime import date
from pathlib import Path

import pytest
from pydantic import ValidationError

from ridelog.errors import RideLogError
from ridelog.loader import load_rides, load_rides_json, save_rides
from ridelog.models import Ride
from ridelog.stats import average_speed, ride_label, speed_kmh, total_km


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
def test_round_trip(tmp_path: Path) -> None:
    rides = load_rides(Path("data/rides.csv"))
    out = tmp_path / "rides.json"
    save_rides(out, rides)
    assert load_rides_json(out) == rides
    
def test_total_km() -> None:
    rides = [
        Ride(day=date(2026, 11, 1), km=10, minutes=30, elevation_m=0),
        Ride(day=date(2026, 11, 2), km=15.5, minutes=40, elevation_m=0),
    ]
    assert total_km(rides) == 25.5    

def test_average_speed() -> None:
    rides = [
        Ride(day=date(2026, 11, 1), km=10, minutes=30, elevation_m=0),  # 20 km/h
        Ride(day=date(2026, 11, 2), km=15.5, minutes=40, elevation_m=0),  # 23.25 km/h
    ]
    assert average_speed(rides) == pytest.approx((20 + 23.25) / 2)

def test_average_speed_of_no_rides() -> None:
    assert average_speed([]) == 0.0    