import uuid
from pathlib import Path
from typing import List, Optional

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

from engines import VieNeuEngine

OUTPUT_DIR = Path(__file__).parent / "outputs"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

app = FastAPI(
    title="VieNeu TTS API",
    description="Local & Commercial-ready Vietnamese TTS API (Phase 1: Preset Voices)",
    version="0.1.0",
)

_engine: Optional[VieNeuEngine] = None


def get_engine() -> VieNeuEngine:
    """Lazy-load the TTS engine once per process."""
    global _engine
    if _engine is None:
        _engine = VieNeuEngine(mode="v3turbo")
    return _engine


class TTSRequest(BaseModel):
    text: str = Field(..., min_length=1, description="Văn bản tiếng Việt cần chuyển thành giọng nói")
    voice: Optional[str] = Field(default=None, description="Tên giọng đọc (lấy từ GET /voices). Bỏ trống để dùng mặc định.")


class VoiceResponse(BaseModel):
    id: str
    name: str
    description: str


@app.get("/health")
def health() -> dict:
    return {"status": "ok", "engine": "vieneu", "mode": "v3turbo"}


@app.get("/voices", response_model=List[VoiceResponse])
def list_voices() -> List[VoiceResponse]:
    engine = get_engine()
    return [VoiceResponse(id=v.id, name=v.name, description=v.description) for v in engine.list_voices()]


@app.post("/tts")
def text_to_speech(req: TTSRequest) -> FileResponse:
    engine = get_engine()
    filename = f"tts_{uuid.uuid4().hex[:10]}.wav"
    out_path = OUTPUT_DIR / filename
    try:
        saved_path = engine.synthesize(text=req.text, output_path=out_path, voice=req.voice)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"TTS synthesis failed: {exc}") from exc

    return FileResponse(
        path=str(saved_path),
        media_type="audio/wav",
        filename=filename,
    )


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("api:app", host="127.0.0.1", port=8000, reload=True)
