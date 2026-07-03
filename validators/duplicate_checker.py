from collections import Counter


# ==========================================================
# DUPLICATE TRAIN NUMBERS
# ==========================================================

def find_duplicate_trains(trains):
    """
    Returns:
        dict {
            train_no: count
        }
    """

    train_numbers = [train.train_no for train in trains]

    counts = Counter(train_numbers)

    duplicates = {
        train_no: count
        for train_no, count in counts.items()
        if count > 1
    }

    return duplicates


# ==========================================================
# DUPLICATE TRAIN STOPS
# ==========================================================

def find_duplicate_train_stops(train_stops):
    """
    Duplicate =
    Same Train +
    Same Station +
    Same Arrival +
    Same Departure
    """

    keys = [

        (
            stop.train_no,
            stop.station_name,
            stop.arrival_time,
            stop.departure_time
        )

        for stop in train_stops

    ]

    counts = Counter(keys)

    duplicates = {
        key: count
        for key, count in counts.items()
        if count > 1
    }

    return duplicates


# ==========================================================
# DUPLICATE STATION NAMES
# ==========================================================

def find_duplicate_station_names(train_stops):
    """
    Counts how many times every station name occurs.
    This is NOT an error.
    Used only for reporting before normalization.
    """

    stations = [

        stop.station_name.strip()

        for stop in train_stops

        if stop.station_name

    ]

    counts = Counter(stations)

    duplicates = {
        station: count
        for station, count in counts.items()
        if count > 1
    }

    return duplicates


# ==========================================================
# SUMMARY
# ==========================================================

def duplicate_report(trains, train_stops):

    duplicate_trains = find_duplicate_trains(trains)

    duplicate_train_stops = find_duplicate_train_stops(train_stops)

    duplicate_station_names = find_duplicate_station_names(train_stops)

    print("\n" + "=" * 70)
    print("DUPLICATE REPORT")
    print("=" * 70)

    print(f"Duplicate Train Numbers : {len(duplicate_trains)}")
    print(f"Duplicate Train Stops   : {len(duplicate_train_stops)}")
    print(f"Duplicate Station Names : {len(duplicate_station_names)}")

    if duplicate_trains:

        print("\nSample Duplicate Train Numbers")

        for train_no, count in list(duplicate_trains.items())[:20]:

            print(f"{train_no} ({count})")

    if duplicate_train_stops:

        print("\nSample Duplicate Stops")

        for stop, count in list(duplicate_train_stops.items())[:10]:

            print(f"{stop} ({count})")

    if duplicate_station_names:

        print("\nSample Duplicate Station Names")

        for station, count in list(duplicate_station_names.items())[:20]:

            print(f"{station} ({count})")

    return {
        "duplicate_trains": duplicate_trains,
        "duplicate_train_stops": duplicate_train_stops,
        "duplicate_station_names": duplicate_station_names,
    }