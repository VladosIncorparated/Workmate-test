from src.controllers.reportController.reportController import ReportController

from src.models.csvDataProvider import CSVDataProvider
from src.models.dictAggregatedStorage import DictAggregatedStorage
from src.models.listArrayStorage import ListArrayStorage

from src.controllers.reportController.reportHandlers.avgReportHandler import AvgReportHandler

from src.views.tabulateTableView import TabulateTableView
from src.views.csvTableView import CSVTableView

import os
import csv

def test_report_controller(tempDir, testDataPath) -> int:
    output_file = os.path.join(tempDir, "output.csv")
    file1 = os.path.join(testDataPath, "employees1.csv")
    file2 = os.path.join(testDataPath, "employees2.csv")
    reference = os.path.join(testDataPath, "report.csv")

    contrioller = ReportController(
        data_provider=CSVDataProvider(
                prepareDTO=lambda row: {
                "name": row["name"],
                "position": row["position"],
                "completed_tasks": int(row["completed_tasks"]),
                "performance": float(row["performance"]),
                "skills": row["skills"].split(", "),
                "team": row["team"],
                "experience_years": int(row["experience_years"])
            },
            paths=[ file1, file2 ]
        ),
        temp_storage=DictAggregatedStorage(),
        temp_array_storage=ListArrayStorage()
    ) 

    contrioller.prepareAggregateReport(
        aggregateFeeld="position",
        sortFeeld="performance",
        sortOder="DESC",
        handlers=[
            AvgReportHandler("performance", "performance")
        ],
        vews=[
            TabulateTableView(),
            CSVTableView(file_path=output_file)
        ]
    )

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