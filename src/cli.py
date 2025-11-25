from src.controllers.reportController.reportController import ReportController

from src.models.csvDataProvider import CSVDataProvider
from src.models.dictAggregatedStorage import DictAggregatedStorage
from src.models.listArrayStorage import ListArrayStorage

from src.controllers.reportController.reportHandlers.avgReportHandler import AvgReportHandler

from src.views.tabulateTableView import TabulateTableView
from src.views.csvTableView import CSVTableView

import argparse
import sys


def parse_args(argv=None):
    """
    Парсер аргументов командной строки.

    :param argv: Список аргументов командной строки. Если None, используется sys.argv.
    :return: Объект с аргументами.
    """
    p = argparse.ArgumentParser()
    p.add_argument("--files", required=True, nargs="+")
    p.add_argument("--report", default="performance")
    return p.parse_args(argv)


def main(argv=None) -> int:
    """
    Главная функция для запуска скрипта.
    :param argv: Список аргументов командной строки. Если None, используется sys.argv.
    :return: Код возврата (0 при успешном выполнении).
    """
    args = parse_args(argv)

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
            paths=args.files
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
            CSVTableView(file_path=args.report)
        ]
    )

    return 0