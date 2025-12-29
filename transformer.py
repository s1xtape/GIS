import csv
import requests
from copy import deepcopy

# =========================
# GOOGLE SHEET (PUBLIC)
# =========================
SPREADSHEET_ID = "12846JbH2PwR0wN8eLVnosg4xujw-04gKyyD6RuElc-4"
SHEET_NAME = "Дані"

CSV_URL = (
    f"https://docs.google.com/spreadsheets/d/{SPREADSHEET_ID}/"
    f"gviz/tq?tqx=out:csv&sheet={SHEET_NAME}"
)

VALUE_START_INDEX = 3
VALUE_END_INDEX = 13


def get_sheet_data():
    response = requests.get(CSV_URL)
    response.raise_for_status()
    reader = csv.reader(response.text.splitlines())
    return list(reader)


def transform_data(rows):
    headers = rows[0]
    data = rows[1:]
    result = []

    for row in data:
        while len(row) < VALUE_END_INDEX:
            row.append(0)

        values = []
        for v in row[VALUE_START_INDEX:VALUE_END_INDEX]:
            try:
                values.append(int(v))
            except ValueError:
                values.append(0)

        max_rows = max(values)
        if max_rows == 0:
            continue

        for i in range(max_rows):
            new_row = deepcopy(row)
            for j, val in enumerate(values):
                new_row[VALUE_START_INDEX + j] = 1 if i < val else 0
            result.append(new_row)

    return headers, result