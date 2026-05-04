import os
from jinja2 import Environment, FileSystemLoader
from playwright.async_api import async_playwright
from app.config import settings

# Настройка Jinja
template_dir = os.path.join(os.path.dirname(__file__), "../templates")
env = Environment(loader=FileSystemLoader(template_dir))

async def render_html(template_name: str, context: dict) -> str:
    """Рендеринг HTML из Jinja шаблона"""
    template = env.get_template(template_name)
    return template.render(**context)

async def generate_pdf_from_html(html_content: str, output_path: str):
    """Сохраняет HTML как PDF через Playwright"""
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()
        await page.set_content(html_content, wait_until="networkidle")
        await page.pdf(path=output_path, format="A4")
        await browser.close()