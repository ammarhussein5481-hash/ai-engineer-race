import csv
from pathlib import Path

from pydantic import ValidationError

from ridelog.errors import RideLogError
from ridelog.models import Ride


def load_rides(path: Path) -> list[Ride]:
    if not path.exists():
        raise RideLogError(f"File not found: {path}")
    rides: list[Ride] = []
    with path.open(newline="") as f:
        for line_number, row in enumerate(csv.DictReader(f), start=2):
            try:
                rides.append(Ride.model_validate(row))
            except ValidationError as err:
                problem = err.errors()[0]
                raise RideLogError(
                    f"{path} line {line_number}: {problem['loc'][0]}: {problem['msg']}"
                ) from err
    return rides
