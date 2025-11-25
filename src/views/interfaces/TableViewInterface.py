from typing import Iterable, Protocol

class TableViewInterface(Protocol):
    """
    Интерфейс для отображения таблицы.
    """
    def __call__(self, items: Iterable[dict]) -> None:
        """
        Отображает элементы в виде таблицы.

        :param items: Итератор элементов для отображения.
        """
        pass