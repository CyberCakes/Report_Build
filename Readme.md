# Report Builder на Jinja

Генератор отчетов из CSV → HTML/PDF.

## Запуск
1. Создать виртуальное окружение: `python -m venv venv`
2. Установить зависимости: `pip install -r requirements.txt`
3. Установить Playwright браузеры: `playwright install`
4. Скопировать `.env.example` → `.env` и заполнить
5. Запустить: `uvicorn app.main:app --reload`
6. Открыть http://127.0.0.1:8000