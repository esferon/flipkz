from dataclasses import dataclass


@dataclass(frozen=True)
class Language:
    code: str
    button_label: str
    name_for_prompt: str
    tts_voice: str


LANGUAGES: dict[str, Language] = {
    "vi": Language(
        code="vi",
        button_label="🇻🇳 Вьетнамский",
        name_for_prompt="Vietnamese",
        tts_voice="vi-VN-HoaiMyNeural",
    ),
    "th": Language(
        code="th",
        button_label="🇹🇭 Тайский",
        name_for_prompt="Thai",
        tts_voice="th-TH-PremwadeeNeural",
    ),
    "ko": Language(
        code="ko",
        button_label="🇰🇷 Корейский",
        name_for_prompt="Korean",
        tts_voice="ko-KR-SunHiNeural",
    ),
}
