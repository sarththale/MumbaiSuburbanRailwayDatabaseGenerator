from collections import defaultdict

from models import Edge


# ==========================================================
# BUILD NETWORK EDGES
# ==========================================================

def build_network(train_stops):
    """
    Creates graph edges from ordered train stops.

    Returns:
        List[Edge]
    """

    edges = []

    grouped = defaultdict(list)

    # Group stops by train
    for stop in train_stops:
        grouped[stop.train_no].append(stop)

    # Build edges
    for train_no, stops in grouped.items():

        stops.sort(key=lambda x: x.stop_sequence)

        for i in range(len(stops) - 1):

            current = stops[i]
            nxt = stops[i + 1]

            travel_time = calculate_travel_time(
                current.departure_time,
                nxt.arrival_time
            )

            edges.append(

                Edge(

                    from_station=current.station_name,

                    to_station=nxt.station_name,

                    train_no=train_no,

                    travel_time=travel_time

                )

            )

    return edges


# ==========================================================
# TIME DIFFERENCE
# ==========================================================

def calculate_travel_time(start, end):

    try:

        sh, sm = map(int, start.split(":"))
        eh, em = map(int, end.split(":"))

        start_minutes = sh * 60 + sm
        end_minutes = eh * 60 + em

        if end_minutes < start_minutes:
            end_minutes += 24 * 60

        return end_minutes - start_minutes

    except Exception:

        return 0


# ==========================================================
# ADJACENCY LIST
# ==========================================================

def build_adjacency(edges):
    """
    Returns

    {
        station : [Edge, Edge, ...]
    }
    """

    graph = defaultdict(list)

    for edge in edges:

        graph[edge.from_station].append(edge)

    return graph


# ==========================================================
# REPORT
# ==========================================================

def network_report(edges):

    print("\n")
    print("=" * 60)
    print("NETWORK BUILDER")
    print("=" * 60)

    print(f"Total Edges : {len(edges)}")

    stations = set()

    for edge in edges:

        stations.add(edge.from_station)
        stations.add(edge.to_station)

    print(f"Total Stations : {len(stations)}")

    print("\nFirst 20 Edges\n")

    for edge in edges[:20]:

        print(

            f"{edge.from_station:<25}"

            f" -> "

            f"{edge.to_station:<25}"

            f"{edge.travel_time:>3} min"

        )

    return