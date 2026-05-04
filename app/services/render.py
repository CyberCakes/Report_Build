import os
from jinja2 import Environment, FileSystemLoader
from playwright.async_api import async_playwright
from app.config import settings
from app import jinja_filters  # импортируем модуль с фильтрами

# Настройка Jinja с кастомными фильтрами
template_dir = os.path.join(os.path.dirname(__file__), "../templates")
env = Environment(loader=FileSystemLoader(template_dir))

# Регистрируем каждый фильтр
env.filters['currency'] = jinja_filters.currency
env.filters['pluralize'] = jinja_filters.pluralize
env.filters['russian_date'] = jinja_filters.russian_date
env.filters['truncate_words'] = jinja_filters.truncate_words
env.filters['mask'] = jinja_filters.mask
env.filters['sort_by'] = jinja_filters.sort_by
env.filters['group_by'] = jinja_filters.group_by

async def render_html(template_name: str, context: dict) -> str:
    """Рендеринг HTML из Jinja шаблона с кастомными фильтрами"""
    template = env.get_template(template_name)
    return template.render(**context)

# Остальной код (generate_pdf_from_html) без изменений
async def generate_pdf_from_html(html_content: str, output_path: str):
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()
        await page.set_content(html_content, wait_until="networkidle")
        await page.pdf(path=output_path, format="A4")
        await browser.close()