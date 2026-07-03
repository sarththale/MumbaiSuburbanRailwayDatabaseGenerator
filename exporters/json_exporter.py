import json
from dataclasses import asdict
from pathlib import Path


# ==========================================================
# EXPORT JSON
# ==========================================================

def export_json(
    stations,
    trains,
    train_stops,
    edges,
    output_file
):
    """
    Exports the complete railway database to JSON.
    """

    database = {

        "stations": [
            asdict(station)
            for station in stations
        ],

        "trains": [
            asdict(train)
            for train in trains
        ],

        "train_stops": [
            asdict(stop)
            for stop in train_stops
        ],

        "edges": [
            asdict(edge)
            for edge in edges
        ],

        "interchanges": [

            asdict(station)

            for station in stations

            if station.is_interchange

        ]

    }

    output_file = Path(output_file)

    with open(
        output_file,
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            database,
            f,
            indent=4,
            ensure_ascii=False,
            default=list      # Converts sets to lists
        )

    print("\nJSON exported successfully.")
    print(output_file)