from collections import defaultdict


# ==========================================================
# DETECT INTERCHANGES
# ==========================================================

def detect_interchanges(stations):
    """
    Marks stations served by more than one railway line.

    Returns:
        List[Station]
    """

    for station in stations:

        station.is_interchange = len(station.lines) > 1

    return stations


# ==========================================================
# GET INTERCHANGE STATIONS
# ==========================================================

def get_interchanges(stations):
    """
    Returns only interchange stations.
    """

    return [

        station

        for station in stations

        if station.is_interchange

    ]


# ==========================================================
# GROUP BY LINE
# ==========================================================

def group_interchanges_by_line(stations):
    """
    Returns

    {
        "Central": [Station, ...],
        "Harbour": [Station, ...]
    }
    """

    grouped = defaultdict(list)

    for station in stations:

        if not station.is_interchange:
            continue

        for line in station.lines:

            grouped[line].append(station)

    return grouped


# ==========================================================
# REPORT
# ==========================================================

def interchange_report(stations):

    interchanges = get_interchanges(stations)

    print("\n")
    print("=" * 60)
    print("INTERCHANGE DETECTOR")
    print("=" * 60)

    print(f"Total Interchanges : {len(interchanges)}")

    print("\nInterchange Stations\n")

    for station in sorted(
        interchanges,
        key=lambda s: s.station_name
    ):

        print(
            f"{station.station_name:<30}"
            f"{', '.join(sorted(station.lines))}"
        )

    return interchanges