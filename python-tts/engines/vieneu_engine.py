from pathlib import Path
from typing import List, Optional, Union

from vieneu import Vieneu

from .base import BaseTTSEngine, VoiceInfo


class VieNeuEngine(BaseTTSEngine):
    """VieNeu-TTS engine (Apache 2.0) supporting preset voices and future voice cloning."""

    def __init__(self, mode: str = "v3turbo", device: str = "auto", backend: str = "auto") -> None:
        self.mode = mode
        self._tts = Vieneu(mode=mode, device=device, backend=backend)

    def list_voices(self) -> List[VoiceInfo]:
        raw_voices = self._tts.list_preset_voices()
        voices: List[VoiceInfo] = []
        for item in raw_voices:
            if isinstance(item, (list, tuple)) and len(item) >= 2:
                label, voice_id = str(item[0]), str(item[1])
                voices.append(VoiceInfo(id=voice_id, name=voice_id, description=label))
            else:
                voice_id = str(item)
                voices.append(VoiceInfo(id=voice_id, name=voice_id))
        return voices

    def synthesize(
        self,
        text: str,
        output_path: Union[str, Path],
        voice: Optional[str] = None,
    ) -> Path:
        cleaned_text = text.strip()
        if not cleaned_text:
            raise ValueError("Text must not be empty.")

        out_path = Path(output_path)
        out_path.parent.mkdir(parents=True, exist_ok=True)

        audio = self._tts.infer(text=cleaned_text, voice=voice)
        self._tts.save(audio, out_path)
        return out_path.resolve()
