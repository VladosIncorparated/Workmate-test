from abc import ABC, abstractmethod
from typing import Iterable

class AggregateReportHandlerInterface(ABC):
    """
    Интерфейс для обработчиков агрегированных данных.
    """

    @abstractmethod
    def __call__ (self, data: Iterable[dict]) -> dict:
        """
        Метод для обработки данных.

        :param data: Итератор для текущей группы данных.
        :return: Словарь с результатом обработки к пиеру avg_test: 4.0.
        """
        pass

    @abstractmethod
    def getFeelds(self) -> list[tuple[str, type]]:
        """
        Возращяет список полей, которые будут полусенны в результате вызова метода __call__.
        
        :return: Список кортежей, где первый элемент - имя поля, второй - тип данных, например [('avg_test', float)].        
        """
        pass