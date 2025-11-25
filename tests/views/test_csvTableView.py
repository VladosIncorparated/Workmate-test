from src.views.csvTableView import CSVTableView
import csv
import os

def test_csv_table_view(tempDir):
    file_path = os.path.join(tempDir, "output.csv")

    table_view = CSVTableView(file_path)

    test_data = [
        {"name": "Alex Ivanov", "position": "Backend Developer", "performance": 4.8},
        {"name": "Maria Petrova", "position": "Frontend Developer", "performance": 4.7},
    ]

    table_view(test_data)

    assert os.path.exists(file_path)

    with open(file_path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = list(reader)

    assert len(rows) == len(test_data)

    for original, written in zip(test_data, rows):
        for key in original:
            assert str(original[key]) == written[key]
