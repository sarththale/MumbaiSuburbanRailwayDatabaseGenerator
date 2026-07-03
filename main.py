from config import (
    PDFS,
    INPUT_DIR,
    STATIONS_CSV,
    TRAINS_CSV,
    TRAIN_STOPS_CSV,
    INTERCHANGES_CSV,
    EDGES_CSV,
    EXCEL_OUTPUT,
    JSON_OUTPUT,
)

from dispatcher import dispatch

from validators.validator import validate_database
from validators.duplicate_checker import duplicate_report
from validators.station_normaliser import (
    normalise_train_stops,
    station_report,
)

from builders.station_builder import (
    build_stations,
    station_report as station_builder_report,
)

from builders.train_builder import (
    build_trains,
    train_report,
)

from builders.network_builder import (
    build_network,
    network_report,
)

from builders.interchange_detector import (
    detect_interchanges,
    interchange_report,
)

from exporters.csv_exporter import export_all_csv
from exporters.excel_exporter import export_excel
from exporters.json_exporter import export_json


# ==========================================================
# MAIN
# ==========================================================

def main():

    print("=" * 80)
    print("MUMBAI SUBURBAN RAILWAY DATABASE GENERATOR")
    print("=" * 80)

    all_trains = []
    all_train_stops = []

    # ======================================================
    # PARSE PDFs
    # ======================================================

    for pdf in PDFS:

        print("\n" + "=" * 80)
        print(f"Parsing : {pdf['file']}")
        print("=" * 80)

        pdf_config = pdf.copy()
        pdf_config["file"] = INPUT_DIR / pdf["file"]

        trains, stops = dispatch(pdf_config)

        all_trains.extend(trains)
        all_train_stops.extend(stops)

    # ======================================================
    # VALIDATION
    # ======================================================

    validate_database(
        all_trains,
        all_train_stops
    )

    duplicate_report(
        all_trains,
        all_train_stops
    )

    # ======================================================
    # NORMALISE STATIONS
    # ======================================================

    print("\nNormalizing station names...")

    all_train_stops = normalise_train_stops(
        all_train_stops
    )

    station_report(all_train_stops)

    # ======================================================
    # BUILD STATIONS
    # ======================================================

    print("\nBuilding stations...")

    stations = build_stations(
        all_train_stops
    )

    station_builder_report(stations)

    # ======================================================
    # BUILD TRAINS
    # ======================================================

    print("\nBuilding trains...")

    trains = build_trains(
        all_trains,
        all_train_stops
    )

    train_report(trains)

    # ======================================================
    # BUILD NETWORK
    # ======================================================

    print("\nBuilding railway network...")

    edges = build_network(
        all_train_stops
    )

    network_report(edges)

    # ======================================================
    # INTERCHANGES
    # ======================================================

    print("\nDetecting interchanges...")

    stations = detect_interchanges(stations)

    interchange_report(stations)

    # ======================================================
    # EXPORT CSV
    # ======================================================

    print("\nExporting CSV files...")

    export_all_csv(
        stations=stations,
        trains=trains,
        train_stops=all_train_stops,
        edges=edges,
        stations_csv=STATIONS_CSV,
        trains_csv=TRAINS_CSV,
        train_stops_csv=TRAIN_STOPS_CSV,
        interchanges_csv=INTERCHANGES_CSV,
        edges_csv=EDGES_CSV,
    )

    # ======================================================
    # EXPORT EXCEL
    # ======================================================

    print("\nExporting Excel workbook...")

    export_excel(
        stations,
        trains,
        all_train_stops,
        edges,
        EXCEL_OUTPUT,
    )

    # ======================================================
    # EXPORT JSON
    # ======================================================

    print("\nExporting JSON...")

    export_json(
        stations,
        trains,
        all_train_stops,
        edges,
        JSON_OUTPUT,
    )

    # ======================================================
    # SUMMARY
    # ======================================================

    print("\n")
    print("=" * 80)
    print("DATABASE GENERATED SUCCESSFULLY")
    print("=" * 80)

    print(f"Stations      : {len(stations)}")
    print(f"Trains        : {len(trains)}")
    print(f"Train Stops   : {len(all_train_stops)}")
    print(f"Interchanges  : {len([s for s in stations if s.is_interchange])}")
    print(f"Edges         : {len(edges)}")

    print("\nOutput Folder")
    print(INPUT_DIR.parent / "output")


# ==========================================================
# ENTRY POINT
# ==========================================================

if __name__ == "__main__":
    main()