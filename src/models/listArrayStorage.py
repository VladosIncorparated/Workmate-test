from typing import Iterable, Protocol, Literal
from .interfaces.arrayStorageInterface import ArrayStorageInterface

class ListArrayStorage(ArrayStorageInterface):
    """
    Временное хранилище данных в виде списка.

    :attr storage: Словарь, где ключами являются имена хранилищ, а значениями - списки записей.
    """
    def __init__(self):
        self.storage: dict[str, list[dict]] = {}

    def createStorage(self, name: str, model: dict[str, type]) -> None:
        self.storage[name] = []

    def add(self, storage: str, record: dict) -> None:
        self.storage[storage].append(record)

    def get(self, storage: str) -> Iterable[dict]:
        return self.storage[storage]

    def getSorted(self, storage: str, sorrtedFeeld: str, oder: Literal["ASC", "DESC"]) -> Iterable[dict]:
        return sorted(
            self.storage[storage],
            key=lambda x: x[sorrtedFeeld],
            reverse=(oder == "DESC")
        )

    def delletStorage(self, storage: str) -> None:
        pass
