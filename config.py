import os
from dataclasses import dataclass
from pathlib import Path
from typing import Optional

BASE_DIR = Path(__file__).resolve().parent


def load_dotenv(env_path: Optional[Path] = None) -> None:
    """Load key=value pairs from a .env file into os.environ without overriding existing vars."""
    target = env_path or (BASE_DIR / ".env")
    if not target.exists():
        return

    for raw_line in target.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, _, value = line.partition("=")
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        if key:
            os.environ.setdefault(key, value)


# Load .env before importing Hugging Face / VieNeu modules
load_dotenv()


def _as_bool(value: str, default: bool = False) -> bool:
    if not value:
        return default
    return value.strip().lower() in {"1", "true", "yes", "on"}


@dataclass(frozen=True)
class Settings:
    app_host: str = os.getenv("APP_HOST", "127.0.0.1")
    app_port: int = int(os.getenv("APP_PORT", "8000"))
    app_reload: bool = _as_bool(os.getenv("APP_RELOAD", "true"), default=True)
    output_dir: Path = BASE_DIR / os.getenv("OUTPUT_DIR", "outputs")

    tts_mode: str = os.getenv("TTS_MODE", "v3turbo")
    tts_device: str = os.getenv("TTS_DEVICE", "auto")
    tts_backend: str = os.getenv("TTS_BACKEND", "auto")
    tts_default_voice: Optional[str] = os.getenv("TTS_DEFAULT_VOICE") or None


settings = Settings()
