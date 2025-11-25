from src.cli import main

import os
import csv

def test_cli(tempDir, testDataPath) -> int:
    output_file = os.path.join(tempDir, "output.csv")
    file1 = os.path.join(testDataPath, "employees1.csv")
    file2 = os.path.join(testDataPath, "employees2.csv")
    reference = os.path.join(testDataPath, "report.csv")

    ret = main(["--files", str(file1), str(file2), "--report", str(output_file)])

    assert os.path.exists(output_file)

    with open(output_file, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = list(reader)

    with open(reference, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        reference_rows = list(reader)

    for i, row in enumerate(rows):
        ref_row = reference_rows[i]
        assert row == ref_row