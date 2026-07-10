from anthropic import Anthropic

from bot.config import ANTHROPIC_API_KEY, CLAUDE_MODEL
from bot.languages import Language

_client = Anthropic(api_key=ANTHROPIC_API_KEY)

_SYSTEM_PROMPT = (
    "You translate spoken Russian into {language}. The source text is a "
    "transcript of a voice message, so it may contain filler words or rough "
    "phrasing — clean that up. Produce a natural, casual translation the way "
    "a native {language} speaker would actually say it in conversation, not "
    "a literal word-for-word translation. Output only the translated text, "
    "nothing else."
)


def translate(russian_text: str, target_language: Language) -> str:
    response = _client.messages.create(
        model=CLAUDE_MODEL,
        max_tokens=1024,
        system=_SYSTEM_PROMPT.format(language=target_language.name_for_prompt),
        messages=[{"role": "user", "content": russian_text}],
    )
    return response.content[0].text.strip()
