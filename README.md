# brs-rating

Программа учёта и анализа балльно-рейтинговой системы студентов.

Программа хранит баллы студентов за контрольные точки дисциплин, считает итоговый процент
и оценку, строит рейтинг группы и сводку по дисциплинам.

## Жизненный цикл и ветки

Проект ведётся по V-модели жизненного цикла. Работы каждого этапа выполняются в своей ветке
и после завершения этапа вливаются в ветку `main`.

| Этап | Ветка |
| --- | --- |
| 1. Планирование и анализ требований | `stage-1-requirements` |
| 2. Создание документации | `stage-2-documentation` |
| 3. Разработка архитектуры проекта | `stage-3-architecture` |
| 4. Реализация | `stage-4-implementation` |
| 5. Тестирование | `stage-5-testing` |
| 6. Развёртывание и сопровождение | `stage-6-deployment` |

Иерархическая структура работ описана в файле [docs/wbs.md](docs/wbs.md).

## Запуск

Нужен Python версии 3.10 или новее. Команда запуска из папки проекта:

    python3 -m brs --help

Примеры команд на готовом наборе данных:

    python3 -m brs --file data/sample_scores.csv rating --group ПИ-101
    python3 -m brs --file data/sample_scores.csv stats
    python3 -m brs --file data/sample_scores.csv debtors

Подробное описание команд: [docs/6_deployment/user_guide.md](docs/6_deployment/user_guide.md).

## Проверка

    python3 -m unittest discover -s tests

## Состав репозитория

| Папка или файл | Содержимое |
| --- | --- |
| `brs/` | исходный код программы |
| `tests/` | модульные тесты |
| `data/sample_scores.csv` | пример данных |
| `docs/` | документы проекта по этапам жизненного цикла |
| `CHANGELOG.md` | журнал изменений |

## Репозиторий

https://github.com/Anton-Reasin/brs-rating
