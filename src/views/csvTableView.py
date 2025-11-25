from itertools import tee
from .interfaces.TableViewInterface import TableViewInterface
from typing import Iterable
import csv

class CSVTableView(TableViewInterface):
    """
    Класс для выгрузки данных в виде csv.
    """
    def __init__(self, file_path: str, encoding="utf-8", newline=""):
        self.file_path = file_path if file_path.endswith('.csv') else f"{file_path}.csv"
        self.encoding = encoding
        self.newline = newline

    def __call__(self, items: Iterable[dict]) -> None:
        [copy_iter, iter] = tee(items)

        fildnames = []
        try:
            first = next(copy_iter)
            fildnames = list(first.keys())
        except StopIteration:
            print("Нет данных")
            return

        with open(self.file_path, mode="w", encoding=self.encoding, newline=self.newline) as f:
            writer = csv.DictWriter(f, fieldnames=fildnames)
            writer.writeheader()
            for row in iter:
                writer.writerow(row)