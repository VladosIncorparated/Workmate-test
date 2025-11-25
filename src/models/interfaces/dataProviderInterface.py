from typing import Iterable, Protocol

class DataProviderInterface(Protocol):
    """
    Интерфейс модели, предоставляющей данные о производительности сотрудников.
    """

    def getPerformanceDTOs(self) -> Iterable[dict]:
        """
        Метод предостовляет итератор DTO из хранилища.
        
        :return: Итератор с объектами PerformanceDTO.
        """
        pass