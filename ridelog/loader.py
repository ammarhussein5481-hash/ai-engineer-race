import csv
from pathlib import Path

from ridelog.models import Ride


def load_rides(path: Path) -> list[Ride]:
    rides: list[Ride] = []
    with path.open(newline="") as f:
        for row in csv.DictReader(f):
            rides.append(Ride.model_validate(row))
    return rides
