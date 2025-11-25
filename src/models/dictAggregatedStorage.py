from .interfaces.aggregatedStorageInterface import AggregatedStorageInterface
from typing import Iterable

class DictAggregatedStorage(AggregatedStorageInterface):
    """
    Временное хранилище агрегированных данных в виде словаря.

    :attr storage: Словарь, где ключами являются имена хранилищ, а значениями - словари с ключами и списками записей.
    """
    def __init__(self):
        self.storage: dict[str, dict[str | None, list[dict]]] = {}

    def createStorage(self, name: str, model: dict[str, type]) -> None:
        self.storage[name] = {}

    def add(self, storage: str, key: str | None, record: dict) -> None:
        self.storage[storage].setdefault(key, []).append(record)

    def get(self, storage: str, key: str | None) -> Iterable[dict]:
        return self.storage[storage].get(key, [])

    def keys(self, storage: str,) -> Iterable[str]:
        return self.storage[storage].keys()

    def delletStorage(self, storage: str) -> None:
        self.storage[storage].clear()