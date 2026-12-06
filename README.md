# ai-engineer-race
[![CI](https://github.com/ammarhussein5481-hash/ai-engineer-race/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/ammarhussein5481-hash/ai-engineer-race/actions/workflows/ci.yml)

My 18-week program to become an AI engineer, one hour a day.
Each week ends with something shipped: typed Python, LLM API work,
RAG and agents, production deployment, and evaluation.

Built by Ammar Hussein. Progress: Stage 1, week 2.

## Ride log

A small command-line program that reads a CSV of bike rides and reports
speed, pace, and climbing for each one, with totals at the end.

## Usage

Install the dependencies:

```
uv sync
```

Run a report, a summary, or export to JSON:

```
uv run python -m ridelog report data/rides.csv
uv run python -m ridelog summary data/rides.csv
uv run python -m ridelog export data/rides.csv rides.json
```

Example output of `report`:

```
2026-11-01 42.5 km 26.8 km/h steady 2.2 min/km 7.3 m/km
2026-11-03 25.0 km 24.2 km/h steady 2.5 min/km 4.8 m/km
2026-11-05 61.2 km 24.5 km/h steady 2.5 min/km 8.8 m/km
2026-11-07 18.4 km 20.1 km/h easy 3.0 min/km 3.3 m/km
2026-11-08 80.0 km 23.4 km/h steady 2.6 min/km 11.2 m/km
2026-11-10 30.5 km 29.5 km/h hard 2.0 min/km 4.9 m/km
2026-11-12 45.0 km 27.6 km/h hard 2.2 min/km 6.2 m/km
2026-11-14 22.0 km 20.3 km/h easy 3.0 min/km 4.1 m/km
2026-11-15 100.3 km 23.1 km/h steady 2.6 min/km 11.5 m/km
2026-11-17 35.7 km 26.1 km/h steady 2.3 min/km 5.6 m/km
2026-12-01 45.0 km 27.6 km/h hard 2.2 min/km 6.2 m/km
Total distance: 505.6 km
Average speed: 24.8 km/h
```
