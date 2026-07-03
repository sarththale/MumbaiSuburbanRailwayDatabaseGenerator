import pdfplumber
import re

from models import Train, TrainStop

TIME_REGEX = re.compile(r"^\d{2}:\d{2}$")


# ==========================================================
# HELPERS
# ==========================================================

def is_valid_time(value):

    if value is None:
        return False

    return bool(TIME_REGEX.match(str(value).strip()))


# ==========================================================
# FIND TR.NO ROWS
# ==========================================================

def find_headers(table):

    headers = []

    for i, row in enumerate(table):

        if not row:
            continue

        first = ""

        if row[0]:
            first = str(row[0]).strip().upper()

        if first.startswith("TR.NO"):
            headers.append(i)

    return headers


# ==========================================================
# EXTRACT TRAINS
# ==========================================================

def extract_trains(header_row, line, direction):

    trains = []

    for cell in header_row[1:]:

        if not cell:
            trains.append(None)
            continue

        train_no = str(cell).strip()

        trains.append(

            Train(

                train_no=train_no,

                line=line,

                direction=direction

            )

        )

    return trains


# ==========================================================
# PARSE ONE TIMETABLE
# ==========================================================

def parse_section(table,
                  start_row,
                  end_row,
                  line,
                  direction):

    trains = extract_trains(
        table[start_row],
        line,
        direction
    )

    stops = []

    

    # Skip:
    # TR.NO
    # Train Numbers
    # Train Type

    for row in table[start_row + 3:end_row]:

        if not row:
            continue

        station = row[0]

        if not station:
            continue

        station = str(station).strip()

        if station == "":
            continue

        for col in range(1, len(row)):

            if col > len(trains):
                break

            train = trains[col - 1]

            if train is None:
                continue

            cell = row[col]

            if not is_valid_time(cell):
                continue

            time = str(cell).strip()

            stops.append(

                TrainStop(

                    train_no=train.train_no,

                    station_name=station,

                    arrival_time=time,

                    departure_time=time,

                    stop_sequence=0,

                    line=line,

                    direction=direction

                )

            )

    

    return trains, stops


# ==========================================================
# PARSE PDF
# ==========================================================

def parse_uran_pdf(pdf_path,
                   line,
                   direction):

    all_trains = []
    all_stops = []

    with pdfplumber.open(pdf_path) as pdf:

        print(f"\nParsing {line} : {pdf_path.name}")

        for page in pdf.pages:

            tables = page.extract_tables()

            if not tables:
                continue

            for table in tables:

                headers = find_headers(table)

                if not headers:
                    continue

                headers.append(len(table))

                for i in range(len(headers) - 1):

                    start = headers[i]
                    end = headers[i + 1]

                    # First timetable = UP
                    # Second timetable = DOWN

                    dirn = "UP" if i == 0 else "DOWN"

                    trains, stops = parse_section(
                        table,
                        start,
                        end,
                        line,
                        dirn
                    )

                    all_trains.extend(
                        [
                            t
                            for t in trains
                            if t is not None
                        ]
                    )

                    all_stops.extend(stops)

    print(f"Trains Parsed : {len(all_trains)}")
    print(f"Stops Parsed  : {len(all_stops)}")

    return all_trains, all_stops