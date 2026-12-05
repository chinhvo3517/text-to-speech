from abc import ABC, abstractmethod
from dataclasses import dataclass
from pathlib import Path
from typing import List, Optional, Union


@dataclass
class VoiceInfo:
    """Metadata for a preset TTS voice."""

    id: str
    name: str
    description: str = ""


class BaseTTSEngine(ABC):
    """Abstract interface for TTS engines so backends can be swapped or extended."""

    @abstractmethod
    def list_voices(self) -> List[VoiceInfo]:
        """Return available preset voices."""

    @abstractmethod
    def synthesize(
        self,
        text: str,
        output_path: Union[str, Path],
        voice: Optional[str] = None,
    ) -> Path:
        """Synthesize text to an audio file at output_path and return the resolved Path."""
