import csv
import sys
import tracemalloc
from collections.abc import Iterator
from pathlib import Path

from ridelog.loader import load_rides
from ridelog.models import Ride


def iter_rides(path: Path) -> Iterator[Ride]:
    with path.open(newline="") as f:
        for row in csv.DictReader(f):
            yield Ride.model_validate(row)


def iter_long_rides(path: Path, min_km: float) -> Iterator[Ride]:
    for ride in iter_rides(path):
        if ride.km > min_km:
            yield ride


def peak_mb() -> float:
    return tracemalloc.get_traced_memory()[1] / 1_000_000


def main(path: str) -> None:
    tracemalloc.start()
    total = sum(ride.km for ride in iter_rides(Path(path)))
    print(f"One at a time: {total:.1f} km, peak memory {peak_mb():.1f} MB")

    tracemalloc.reset_peak()
    rides = load_rides(Path(path))
    total = sum(ride.km for ride in rides)
    print(f"All at once: {total:.1f} km, peak memory {peak_mb():.1f} MB")


if __name__ == "__main__":
    main(sys.argv[1])
