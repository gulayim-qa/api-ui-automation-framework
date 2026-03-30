# API UI Automation Framework

Автотестовый фреймворк для проверки UI и API, реализованный на Python с использованием Playwright и Pytest.
Решение ориентировано на end-to-end тестирование пользовательских сценариев, валидацию бизнес-логики через API и обеспечение стабильности ключевых процессов системы.
Фреймворк спроектирован с учетом масштабирования, переиспользования компонентов и удобства поддержки.

### Клонирование репозитория
```bash
git clone https://github.com/gulayim-qa/api-ui-automation-framework.git
cd api-ui-automation-framework
Подготовка окружения
Создание виртуального окружения:
python -m venv venv

Активация (Windows):
venv\Scripts\activate

Установка зависимостей
pip install -r requirements.txt

Установка браузеров
playwright install

Запуск тестов
pytest

Формирование отчета
pytest --alluredir=allure-results
allure serve allure-results
