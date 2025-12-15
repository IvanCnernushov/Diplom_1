## Задание 1: Юнит-тесты

### Автотесты для проверки программы, которая помогает заказать бургер в Stellar Burgers

### Реализованные сценарии

Созданы юнит-тесты, покрывающие классы `Bun`, `Burger`, `Ingredient`, `Database`

Процент покрытия 100% (отчет: `htmlcov/index.html`)

### Структура проекта

- `praktikum` - пакет, содержащий код программы
- `tests` - пакет, содержащий тесты, разделенные по классам. Например, `bun_test.py`, `burger_test.py` и т.д.

### Запуск автотестов

**Установка зависимостей**

> `$ pip install -r requirements.txt`

**Запуск автотестов и создание HTML-отчета о покрытии**

>  `$ pytest --cov=praktikum --cov-report=html`




$ pytest --cov=praktikum --cov-report=html
============================= test session starts =============================
platform win32 -- Python 3.13.5, pytest-7.4.0, pluggy-1.6.0
rootdir: D:\Git\Diplom\Diplom_1
plugins: allure-pytest-2.15.0, cov-4.1.0
collected 12 items

tests\test_burger.py ............                                        [100%]

---------- coverage: platform win32, python 3.13.5-final-0 -----------
Coverage HTML written to dir htmlcov


============================= 12 passed in 0.33s ==============================
# Diplom_2
