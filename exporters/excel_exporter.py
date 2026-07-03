from dataclasses import asdict
from pathlib import Path

from openpyxl import Workbook


# ==========================================================
# CONVERT VALUE
# ==========================================================

def convert_value(value):
    """
    Convert Python objects into Excel-friendly values.
    """

    if value is None:
        return ""

    if isinstance(value, set):
        return ", ".join(sorted(value))

    if isinstance(value, list):
        return ", ".join(map(str, value))

    if isinstance(value, tuple):
        return ", ".join(map(str, value))

    if isinstance(value, dict):
        return str(value)

    return value


# ==========================================================
# AUTO FIT
# ==========================================================

def autofit(ws):

    for column in ws.columns:

        length = 0

        letter = column[0].column_letter

        for cell in column:

            try:

                value = str(cell.value)

                if len(value) > length:
                    length = len(value)

            except Exception:
                pass

        ws.column_dimensions[letter].width = min(length + 2, 40)


# ==========================================================
# WRITE SHEET
# ==========================================================

def write_sheet(workbook, sheet_name, data):

    ws = workbook.create_sheet(title=sheet_name)

    if not data:
        return

    headers = list(asdict(data[0]).keys())

    ws.append(headers)

    for item in data:

        row = []

        for value in asdict(item).values():

            row.append(
                convert_value(value)
            )

        ws.append(row)

    autofit(ws)


# ==========================================================
# EXPORT EXCEL
# ==========================================================

def export_excel(
    stations,
    trains,
    train_stops,
    edges,
    output_file
):

    wb = Workbook()

    # Remove default sheet
    wb.remove(wb.active)

    # Stations
    write_sheet(
        wb,
        "Stations",
        stations
    )

    # Trains
    write_sheet(
        wb,
        "Trains",
        trains
    )

    # Train Stops
    write_sheet(
        wb,
        "Train Stops",
        train_stops
    )

    # Edges
    write_sheet(
        wb,
        "Edges",
        edges
    )

    # Interchanges
    interchanges = [

        station

        for station in stations

        if station.is_interchange

    ]

    write_sheet(
        wb,
        "Interchanges",
        interchanges
    )

    output_file = Path(output_file)

    wb.save(output_file)

    print("\nExcel exported successfully.")
    print(output_file)