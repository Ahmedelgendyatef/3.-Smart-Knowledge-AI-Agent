
from pathlib import Path
from pydantic_settings import BaseSettings


BASE_DIR = Path(__file__).resolve().parent.parent.parent


class Settings(BaseSettings):

    APP_NAME: str = "Smart Knowledge AI Agent"

    APP_VERSION: str = "1.0.0"

    OLLAMA_MODEL: str = "qwen2.5:7b-instruct"

    OLLAMA_BASE_URL: str = "http://localhost:11434"

    UPLOAD_DIR: Path = BASE_DIR / "data" / "uploads"

    CHROMA_DIR: Path = BASE_DIR / "data" / "chroma_db"

    MAX_FILE_SIZE: int = 10 * 1024 * 1024

    ALLOWED_EXTENSIONS: set[str] = {".pdf", ".txt"}


settings = Settings()

settings.UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

settings.CHROMA_DIR.mkdir(parents=True, exist_ok=True)
