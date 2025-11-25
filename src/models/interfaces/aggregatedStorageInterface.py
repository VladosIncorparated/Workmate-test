from typing import Iterable, Protocol

class AggregatedStorageInterface(Protocol):
    """
    Интерфейс для временного хранилищa агрегированных данных.
    """
    def createStorage(self, name: str, model: dict[str, type]) -> None:
        """
        Создает новое хранилище с заданным именем.

        :param name: Имя хранилища.
        :param model: Модель данных, которая будет использоваться в хранилище.
        """
        pass

    def add(self, storage: str, key: str | None, record: dict) -> None:
        """
        Добавляет запись в хранилище к ключу key.

        :param storage: Имя хранилища.
        :param key: Ключ для записи (может быть None).
        :param record: Запись для добавления в хранилище.
        """
        pass

    def get(self, storage: str, key: str | None) -> Iterable[dict]:
        """
        Получает записи из хранилища по ключу key.

        :param storage: Имя хранилища.
        :param key: Ключ для получения записей (может быть None).
        :return: Итератор записей из хранилища с ключём key.
        """
        pass

    def keys(self, storage: str) -> Iterable[str | None]:
        """
        Получает все ключи в хранилище.

        :param storage: Имя хранилища.
        :return: Итератор ключей в хранилище.
        """
        pass

    def delletStorage(self, storage: str) -> None:
        """
        Удаляет хранилище с заданным именем.
        
        :param storage: Имя хранилища для удаления.
        """
        pass
