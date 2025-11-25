from itertools import tee
from .interfaces.TableViewInterface import TableViewInterface
from tabulate import tabulate
from typing import Iterable

class TabulateTableView(TableViewInterface):
    """
    Класс для отображения данных в виде таблицы с использованием библиотеки tabulate.
    """
    def __call__(self, items: Iterable[dict]) -> None:
        [copy_iter, iter] = tee(items)

        try:
            first = next(copy_iter)
        except StopIteration:
            print("Нет данных")
            return

        print(tabulate(tabular_data=iter, headers="keys", tablefmt="grid"))