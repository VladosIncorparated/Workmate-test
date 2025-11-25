from typing import Iterable, Protocol, Literal

class ArrayStorageInterface(Protocol):
    """
    Интерфейс для временного хранилища данных в виде массива.
    """
    def createStorage(self, name: str, model: dict[str, type]) -> None:
        """
        Создает новое хранилище с заданным именем.

        :param name: Имя хранилища.
        :param model: Модель данных, которая будет использоваться в хранилище.
        """
        pass

    def add(self, storage: str, record: dict) -> None:
        """
        Добавляет запись в хранилище.

        :param storage: Имя хранилища.
        :param record: Запись для добавления в хранилище.
        """
        pass

    def get(self, storage: str) -> Iterable[dict]:
        """
        Получает все записи из хранилища.

        :param storage: Имя хранилища.
        :return: Итератор записей из хранилища.
        """
        pass

    def getSorted(self, storage: str, sorrtedFeeld: str, oder: Literal["ASC", "DESC"]) -> Iterable[dict]:
        """
        Получает отсортированные записи из хранилища.

        :param storage: Имя хранилища.
        :param sorrtedFeeld: Поле для сортировки.
        :param oder: Порядок сортировки ("ASC" или "DESC").
        :return: Итератор отсортированных записей из хранилища.
        """
        pass

    def delletStorage(self, storage: str) -> None:
        """
        Удаляет хранилище с заданным именем.
        
        :param storage: Имя хранилища для удаления.
        """
        pass
