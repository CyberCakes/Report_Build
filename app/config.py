from pydantic_settings import BaseSettings  # или pydantic.BaseSettings
from dotenv import load_dotenv

load_dotenv()


class Settings(BaseSettings):
	APP_NAME: str = "Report Builder"
	DEBUG: bool = True
	UPLOAD_DIR: str = "uploads"

	# Email settings (опционально)
	MAIL_USERNAME: str = ""
	MAIL_PASSWORD: str = ""
	MAIL_FROM: str = ""
	MAIL_PORT: int = 587
	MAIL_SERVER: str = "smtp.gmail.com"

	class Config:
		env_file = ".env"


settings = Settings()