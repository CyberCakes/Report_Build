import re
from datetime import datetime
from typing import Any, List

# Фильтр 1: форматирование валюты (рубли с копейками)
def currency(value: Any, symbol: str = "₽") -> str:
    """Преобразует число в читаемый вид валюты: 1234.5 -> 1 234.50 ₽"""
    try:
        num = float(value)
        # Округляем до 2 знаков, добавляем разделитель тысяч
        formatted = f"{num:,.2f}".replace(",", " ").replace(".", ",")
        return f"{formatted} {symbol}"
    except (ValueError, TypeError):
        return f"0,00 {symbol}"

# Фильтр 2: склонение существительных после чисел
def pluralize(value: int, forms: List[str]) -> str:
    """
    Возвращает правильную форму слова в зависимости от числа.
    forms = ['товар', 'товара', 'товаров']
    """
    try:
        num = int(value)
        if num % 10 == 1 and num % 100 != 11:
            return forms[0]
        elif 2 <= num % 10 <= 4 and (num % 100 < 10 or num % 100 >= 20):
            return forms[1]
        else:
            return forms[2]
    except (ValueError, TypeError):
        return forms[2]

# Фильтр 3: русская дата (10 января 2025)
def russian_date(date_obj, format_type: str = "full") -> str:
    """
    Форматирует дату на русском.
    format_type: 'full' -> 10 января 2025 г., 'short' -> 10.01.2025
    """
    if isinstance(date_obj, str):
        try:
            date_obj = datetime.fromisoformat(date_obj)
        except:
            return "неверная дата"
    if not isinstance(date_obj, datetime):
        return ""

    months = [
        "января", "февраля", "марта", "апреля", "мая", "июня",
        "июля", "августа", "сентября", "октября", "ноября", "декабря"
    ]
    if format_type == "full":
        return f"{date_obj.day} {months[date_obj.month-1]} {date_obj.year} г."
    else:
        return date_obj.strftime("%d.%m.%Y")

# Фильтр 4: обрезка текста с сохранением целых слов
def truncate_words(text: str, length: int = 50, suffix: str = "...") -> str:
    """Обрезает текст до указанного количества символов, не разрывая слова."""
    if len(text) <= length:
        return text
    # Ищем последний пробел в пределах length
    truncated = text[:length]
    last_space = truncated.rfind(' ')
    if last_space > 0:
        truncated = truncated[:last_space]
    return truncated + suffix

# Фильтр 5: скрытие части номера телефона или email (для конфиденциальности)
def mask(value: str, visible_start: int = 2, visible_end: int = 2, mask_char: str = "*") -> str:
    """
    Маскирует строку, оставляя видимыми первые visible_start и последние visible_end символов.
    Пример: mask("89123456789", 2, 2) -> 89******89
    """
    if not isinstance(value, str):
        return ""
    if len(value) <= visible_start + visible_end:
        return value
    middle_length = len(value) - visible_start - visible_end
    return value[:visible_start] + mask_char * middle_length + value[-visible_end:]

# Фильтр 6: сортировка списка словарей по ключу
def sort_by(iterable, key: str, reverse: bool = False):
    """Сортирует список словарей по указанному ключу."""
    if not iterable:
        return []
    return sorted(iterable, key=lambda x: x.get(key, ""), reverse=reverse)

# Фильтр 7: группировка списка словарей по ключу (возвращает словарь)
def group_by(iterable, key: str):
    """Группирует список словарей по значению ключа."""
    groups = {}
    for item in iterable:
        group_key = item.get(key)
        if group_key not in groups:
            groups[group_key] = []
        groups[group_key].append(item)
    return groups