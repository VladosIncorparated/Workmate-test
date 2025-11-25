import csv
from typing import Iterable, Callable

from .interfaces.dataProviderInterface import DataProviderInterface

class CSVDataProvider(DataProviderInterface):
    """
    Провйдер данных из CSV файлов.

    :attr prepareDTO: Функция для получения DTO из строки CSV.
    :attr paths: Список путей к CSV файлам.
    :attr encoding: Кодировка файлов (по умолчанию 'utf-8').
    :attr newline: Символ новой строки (по умолчанию '').
    """
    def __init__(self, prepareDTO: Callable, paths: list[str], encoding="utf-8", newline=""):
        """
        Инициализация модели с путями к CSV файлам.

        :param prepareDTO: Функция для получения DTO из строки CSV.
        :param paths: Список путей к CSV файлам.
        :param encoding: Кодировка файлов (по умолчанию 'utf-8').
        :param newline: Символ новой строки (по умолчанию '').
        """
        self.prepareDTO = prepareDTO
        self.paths = paths
        self.encoding = encoding
        self.newline = newline

    def getDTOs(self) -> Iterable[dict]:
        for path in self.paths:
            with open(path, mode='r', encoding=self.encoding, newline=self.newline) as file:
                reader = csv.DictReader(file)
                for row in reader:
                    row = self.prepareDTO(row)
                    yield row