import csv
import json
import logging
from pathlib import Path

from pydantic import ValidationError

from ridelog.errors import RideLogError
from ridelog.models import Ride

logger = logging.getLogger(__name__)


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
    logger.info("Loaded %d rides from %s", len(rides), path)
    return rides


def save_rides(path: Path, rides: list[Ride]) -> None:
    records = [ride.model_dump(mode="json") for ride in rides]
    path.write_text(json.dumps(records, indent=2))
    logger.info("Saved %d rides to %s", len(rides), path)


def load_rides_json(path: Path) -> list[Ride]:
    records = json.loads(path.read_text())
    return [Ride.model_validate(record) for record in records]
