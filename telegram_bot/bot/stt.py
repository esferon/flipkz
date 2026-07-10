from faster_whisper import WhisperModel

from bot.config import WHISPER_MODEL_SIZE

_model = WhisperModel(WHISPER_MODEL_SIZE, device="cpu", compute_type="int8")


def transcribe(audio_path: str) -> str:
    segments, _info = _model.transcribe(audio_path, language="ru")
    return " ".join(segment.text.strip() for segment in segments).strip()
