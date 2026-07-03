import csv
from dataclasses import asdict
from pathlib import Path


# ==========================================================
# GENERIC CSV EXPORT
# ==========================================================

def export_csv(data, output_file):
    """
    Exports a list of dataclass objects to CSV.
    """

    if not data:
        print(f"Skipped {output_file.name} (No Data)")
        return

    output_file = Path(output_file)

    with open(output_file, "w", newline="", encoding="utf-8") as f:

        writer = csv.DictWriter(
            f,
            fieldnames=asdict(data[0]).keys()
        )

        writer.writeheader()

        for item in data:
            writer.writerow(asdict(item))

    print(f"✓ Exported {output_file.name}")


# ==========================================================
# STATIONS
# ==========================================================

def export_stations(stations, output_file):

    export_csv(
        stations,
        output_file
    )


# ==========================================================
# TRAINS
# ==========================================================

def export_trains(trains, output_file):

    export_csv(
        trains,
        output_file
    )


# ==========================================================
# TRAIN STOPS
# ==========================================================

def export_train_stops(train_stops, output_file):

    export_csv(
        train_stops,
        output_file
    )


# ==========================================================
# EDGES
# ==========================================================

def export_edges(edges, output_file):

    export_csv(
        edges,
        output_file
    )


# ==========================================================
# INTERCHANGES
# ==========================================================

def export_interchanges(stations, output_file):
    """
    Exports only interchange stations.
    """

    interchanges = [

        station

        for station in stations

        if station.is_interchange

    ]

    export_csv(
        interchanges,
        output_file
    )


# ==========================================================
# EXPORT ALL
# ==========================================================

def export_all_csv(
    stations,
    trains,
    train_stops,
    edges,
    stations_csv,
    trains_csv,
    train_stops_csv,
    interchanges_csv,
    edges_csv,
):

    print("\n")
    print("=" * 60)
    print("CSV EXPORTER")
    print("=" * 60)

    export_stations(
        stations,
        stations_csv
    )

    export_trains(
        trains,
        trains_csv
    )

    export_train_stops(
        train_stops,
        train_stops_csv
    )

    export_interchanges(
        stations,
        interchanges_csv
    )

    export_edges(
        edges,
        edges_csv
    )

    print("\nCSV Export Complete")