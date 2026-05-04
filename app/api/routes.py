import os
import uuid
import csv
from fastapi import APIRouter, UploadFile, File, Form, BackgroundTasks, HTTPException
from fastapi.responses import HTMLResponse, FileResponse
from app.services.renderer import render_html, generate_pdf_from_html
from app.config import settings

router = APIRouter()


@router.post("/generate", response_class=HTMLResponse)
async def generate_report(
		background_tasks: BackgroundTasks,
		file: UploadFile = File(...),
		template_name: str = Form("report_simple.html"),
		send_email: bool = Form(False),
		email_to: str = Form("")
):
	# 1. Сохраняем загруженный CSV
	os.makedirs(settings.UPLOAD_DIR, exist_ok=True)
	file_path = os.path.join(settings.UPLOAD_DIR, f"{uuid.uuid4()}.csv")
	with open(file_path, "wb") as f:
		content = await file.read()
		f.write(content)

	# 2. Читаем CSV в список словарей
	data = []
	with open(file_path, "r", encoding="utf-8") as f:
		reader = csv.DictReader(f)
		for row in reader:
			# Преобразуем числовые поля (опционально)
			row["quantity"] = int(row.get("quantity", 0))
			row["price"] = float(row.get("price", 0))
			data.append(row)

	# 3. Рендерим HTML
	context = {
		"data": data,
		"now": __import__("datetime").datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
	}
	html_output = await render_html(template_name, context)

	# 4. Генерируем PDF (фоном, если нужно)
	pdf_path = os.path.join(settings.UPLOAD_DIR, f"{uuid.uuid4()}.pdf")
	await generate_pdf_from_html(html_output, pdf_path)

	# 5. Если запрошена отправка email – задача в фон (упрощённо)
	if send_email and email_to:
		# background_tasks.add_task(send_email_with_pdf, email_to, pdf_path)
		pass

	# 6. Возвращаем HTML для предпросмотра
	return html_output


@router.get("/download/{filename}")
async def download_pdf(filename: str):
	file_path = os.path.join(settings.UPLOAD_DIR, filename)
	if not os.path.exists(file_path):
		raise HTTPException(404, "Файл не найден")
	return FileResponse(file_path, media_type="application/pdf", filename=filename)