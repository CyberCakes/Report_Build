from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from app.api.routes import router
from app.config import settings

app = FastAPI(title=settings.APP_NAME)

app.include_router(router, prefix="/api")

# Простой HTML-интерфейс (можно через Jinja, но для простоты – статический)
@app.get("/")
async def root():
    return """
    <html>
        <body>
            <h2>Генератор отчетов</h2>
            <form action="/api/generate" method="post" enctype="multipart/form-data">
                <input type="file" name="file" accept=".csv" required><br>
                <select name="template_name">
                    <option value="report_simple.html">Простой отчет</option>
                </select><br>
                <label>Отправить на email: <input type="checkbox" name="send_email" value="true"></label><br>
                <input type="email" name="email_to" placeholder="Email"><br>
                <button type="submit">Сгенерировать</button>
            </form>
        </body>
    </html>
    """