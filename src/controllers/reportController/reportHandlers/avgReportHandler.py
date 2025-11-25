from .interfaces.aggregateReportHandlerInterface import AggregateReportHandlerInterface
from typing import Iterable

class AvgReportHandler(AggregateReportHandlerInterface):
    """
    Обработчик для вычисления среднего значения по указанному полю.

    :attr field_name: - имя поля, по которому будет вычисляться среднее значение.
    :attr result_field_name: - имя поля, в котором будет храниться результат.
    """
    def __init__(self, field_name: str, result_field_name: str):
        self.field_name = field_name
        self.result_field_name = result_field_name

    def __call__ (self, data: Iterable[dict]) -> dict:
        """
        Метод для обработки данных, вычисляющий среднее значение для текущей группы данных.

        :param data: Итератор для текущей группы данных.
        :return: Словарь с результатом обработки, например {'avg_test': 4.0}.
        """
        total = 0.0
        count = 0

        for dto in data:
            value = dto[self.field_name]
            total += value
            count += 1

        avg = total / count if count > 0 else None
        return { self.result_field_name: avg }
        

    def getFeelds(self) -> list[tuple[str, type]]:
        return [ (self.result_field_name, float) ]