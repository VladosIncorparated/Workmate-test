# Developer Performance Report

ТЗ https://docs.google.com/document/d/1QwinJt_NBghu9O3qBQ7CvvjW7RykHizJjmrZuRwa37M/edit?tab=t.0

Этот скрипт предназначен для анализа эффективности работы разработчиков на основе CSV-файлов с данными о закрытых задачах. Он формирует отчёты в консоль в виде таблицы. 

## Установка

Склонируйте репозиторий и установите зависимости для тестов:

```bash
git clone <URL_REPOSITORY>
cd <PROJECT_DIRECTORY>
pip install -r requirements.txt
```

## Запуск
``` bash
python main.py --files tests/data/employees1.csv tests/data/employees2.csv --report performance
```
где `--files` - обрабатываемые файлы, `--report` - имя(путь) выходного csv

(в ТЗ не восем понятно зо что отвечает `--report`, если это должно быть название выходного столбца, то изменить строки `56`: `sortFeeld="performance",` на `sortFeeld=args.report,` и `59`: `AvgReportHandler("performance", "performance")` на `AvgReportHandler("performance", args.report)`)

## Пример выполнения
![Пример отчета](img/report.png)

## Тестирование
```bash
> pytest --cov=src -s -v
```

![Результат теста](img/test.png)