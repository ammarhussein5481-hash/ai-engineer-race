from pathlib import Path

from ridelog.stream import iter_long_rides


def test_iter_long_rides_keeps_only_long_ones(tmp_path: Path) -> None:
    rides_file = tmp_path / "rides.csv"
    rides_file.write_text(
        "day,km,minutes,elevation_m\n"
        "2026-11-01,10,30,0\n"
        "2026-11-02,50,120,0\n"
        "2026-11-03,80,200,0\n"
    )
    result = list(iter_long_rides(rides_file, min_km=50.0))
    assert len(result) == 1
    assert result[0].km == 80.0
