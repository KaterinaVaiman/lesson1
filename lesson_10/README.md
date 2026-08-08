# Домашняя работа 10 — отчётность в Allure

Проект содержит два UI-теста из домашней работы № 7, переработанные по
паттерну Page Object и размеченные для Allure:

- сложение `7 + 8` в медленном калькуляторе;
- оформление заказа из трёх товаров в SauceDemo.

Для каждого теста заданы `title`, `description`, `feature` и `severity`.
Действия и проверки оформлены как Allure-шаги. Все методы Page-классов имеют
аннотации типов и docstring с описанием параметров и возвращаемых значений.

## Установка

Нужны Python 3.10 или новее, Google Chrome, Mozilla Firefox и Java 8 или
новее для Allure Commandline. Selenium Manager автоматически подберёт
WebDriver для установленной версии браузера.

Из корня репозитория установите Python-зависимости:

```bash
python -m pip install -r lesson_10/requirements.txt
```

Allure Commandline устанавливается отдельно по официальной инструкции:
<https://allurereport.org/docs/install/>.

## Запуск тестов и формирование результатов

Запустите тесты из корня репозитория и сохраните данные для отчёта:

```bash
pytest lesson_10 --alluredir=allure-results
```

Для запуска браузеров без видимого окна сначала задайте переменную окружения.

PowerShell:

```powershell
$env:HEADLESS="true"
pytest lesson_10 --alluredir=allure-results
```

macOS/Linux:

```bash
HEADLESS=true pytest lesson_10 --alluredir=allure-results
```

## Просмотр Allure-отчёта

Сформировать временный отчёт и сразу открыть его в браузере:

```bash
allure serve allure-results
```

Или создать постоянный отчёт, а затем открыть его:

```bash
allure generate allure-results -o allure-report --clean
allure open allure-report
```

Папки `allure-results` и `allure-report` добавлены в `.gitignore` и не
публикуются в репозитории.

## Проверка стиля

В условии домашней работы команда содержит имя `10_lesson`, но ранее явно
указано создать папку `lesson_10`. Для фактически созданной папки используется
команда:

```bash
flake8 lesson_10
```
