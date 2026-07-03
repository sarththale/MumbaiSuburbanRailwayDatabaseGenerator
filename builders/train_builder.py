from collections import defaultdict


# ==========================================================
# BUILD TRAIN ROUTES
# ==========================================================

def build_trains(trains, train_stops):
    """
    Completes Train objects using parsed TrainStops.

    Sets:
        - origin
        - destination

    Returns:
        List[Train]
    """

    stops_by_train = defaultdict(list)

    for stop in train_stops:
        stops_by_train[stop.train_no].append(stop)

    complete_trains = []

    for train in trains:

        stops = stops_by_train.get(train.train_no, [])

        if not stops:
            continue

        stops.sort(key=lambda x: x.stop_sequence)

        train.origin = stops[0].station_name
        train.destination = stops[-1].station_name

        complete_trains.append(train)

    return complete_trains


# ==========================================================
# TRAIN LOOKUP
# ==========================================================

def create_train_lookup(trains):

    return {

        train.train_no: train

        for train in trains

    }


# ==========================================================
# TRAIN ROUTE LOOKUP
# ==========================================================

def create_route_lookup(train_stops):

    routes = defaultdict(list)

    for stop in train_stops:

        routes[stop.train_no].append(stop)

    for train_no in routes:

        routes[train_no].sort(
            key=lambda x: x.stop_sequence
        )

    return routes


# ==========================================================
# REPORT
# ==========================================================

def train_report(trains):

    print("\n")
    print("=" * 60)
    print("TRAIN BUILDER")
    print("=" * 60)

    print(f"Unique Trains : {len(trains)}")

    complete = 0
    incomplete = 0

    for train in trains:

        if train.origin and train.destination:
            complete += 1
        else:
            incomplete += 1

    print(f"Complete Routes : {complete}")
    print(f"Incomplete      : {incomplete}")

    print("\nFirst 20 Trains\n")

    for train in trains[:20]:

        print(
            f"{train.train_no:<8}"
            f"{train.line:<18}"
            f"{train.direction:<8}"
            f"{str(train.origin):<25}"
            f"{str(train.destination)}"
        )