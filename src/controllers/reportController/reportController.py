from typing import Literal
import uuid

from src.models.interfaces.dataProviderInterface import DataProviderInterface

from src.models.interfaces.aggregatedStorageInterface import AggregatedStorageInterface
from src.models.interfaces.arrayStorageInterface import ArrayStorageInterface

from .reportHandlers.interfaces.aggregateReportHandlerInterface import AggregateReportHandlerInterface

from src.views.interfaces.TableViewInterface import TableViewInterface

class ReportController:
    """
    Контроллер для формирования отчетов.

    :attr data_provider: Источник данных, предоставляющий DTO для вормирования отчётов.
    :attr temp_storage: Временное хранилище для агрегированных данных.
    :attr temp_array_storage: Временное хранилище для массивов данных.
    """

    def __init__(self, data_provider: DataProviderInterface, temp_storage: AggregatedStorageInterface, temp_array_storage: ArrayStorageInterface):
        """
        :param data_provider: Источник данных, предоставляющий DTO для формирования отчётов.
        :param temp_storage: Временное хранилище для агрегированных данных.
        :param temp_array_storage: Временное хранилище для массивов данных.
        """
        self.data_provider = data_provider
        self.temp_storage = temp_storage
        self.temp_array_storage = temp_array_storage


    def prepareAggregateReport(self, aggregateFeeld: str, sortFeeld:str, sortOder: Literal["ASC", "DESC"],  handlers: list[AggregateReportHandlerInterface], vews: list[TableViewInterface] = []) -> None:
        """
        Подготавливает агрегированный отчет.

        :param aggregateFeeld: Поле, по которому будет производиться агрегация.
        :param sortFeeld: Поле, по которому будет производиться сортировка агрегированных данных.
        :param sortOder: Порядок сортировки агрегированных данных. Может быть "ASC" или "DESC".
        :param handlers: Список обработчиков, которые будут применены к агрегированным данным.
        :param vews: Список представлений, которые будут отображать агрегированные данные.
        :raises ValueError: Если произощёл конфликт имен полей в обработчиках. 
        """
        
        id = uuid.uuid4()

        resFeelds = ReportController.getAggregateReportHandlersResutFeelds(handlers)

        temp_storage_name = f"temp_storage_{id}"
        self.temp_storage.createStorage(temp_storage_name, resFeelds)

        temp_array_storage_name = f"temp_array_storage_{id}"
        self.temp_array_storage.createStorage(temp_array_storage_name, resFeelds)

        for dto in self.data_provider.getDTOs():
            self.temp_storage.add(temp_storage_name, dto[aggregateFeeld], dto)

        for key in self.temp_storage.keys(temp_storage_name):
            item = {aggregateFeeld: key}
            for handler in handlers:
                gen_key = self.temp_storage.get(temp_storage_name, key)
                item.update(handler(gen_key))
            
            self.temp_array_storage.add(temp_array_storage_name, item)


        for vew in vews:
            vew(
                self.temp_array_storage.getSorted(temp_array_storage_name, sortFeeld, sortOder)
            )

        self.temp_storage.delletStorage(temp_storage_name)
        self.temp_array_storage.delletStorage(temp_array_storage_name)
    

    def getAggregateReportHandlersResutFeelds(handlers: list[AggregateReportHandlerInterface]) -> dict[str, type]:
        """
        Объединяет поля от разных обработчиков в один список.

        :param handlers: Список обработчиков, которые будут применены к агрегированным данным.
        :return: Словарь, где ключи - имена полей, а значения их типы.
        :raise ValueError: Если обнаружен конфликт имен полей между обработчиками.
        :return: Словарь, где ключи - имена полей, а значения - типы полей.
        """
        merged: dict[str, type] = {}

        for handler in handlers:
            for field_name, field_type in handler.getFeelds():
                if field_name in merged:
                    ValueError(f"Conflict for field '{field_name}': {merged[field_name]} != {field_type}")
                merged[field_name] = field_type

        return merged
