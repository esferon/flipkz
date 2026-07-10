import asyncio
import logging
import tempfile
from pathlib import Path

from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import (
    Application,
    CallbackQueryHandler,
    CommandHandler,
    ContextTypes,
    MessageHandler,
    filters,
)

from bot.config import TELEGRAM_BOT_TOKEN
from bot.languages import LANGUAGES
from bot.stt import transcribe
from bot.translator import translate
from bot.tts import synthesize_to_ogg

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def _language_keyboard() -> InlineKeyboardMarkup:
    buttons = [
        [InlineKeyboardButton(lang.button_label, callback_data=f"lang:{lang.code}")]
        for lang in LANGUAGES.values()
    ]
    return InlineKeyboardMarkup(buttons)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        "Привет! Выбери язык, на который переводить твои голосовые сообщения:",
        reply_markup=_language_keyboard(),
    )


async def language_selected(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    await query.answer()
    code = query.data.split(":", 1)[1]
    context.user_data["lang"] = code
    await query.edit_message_text(f"Готово! Теперь переводим на {LANGUAGES[code].button_label}.\nПришли голосовое сообщение.")


async def handle_voice(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    lang_code = context.user_data.get("lang")
    if lang_code is None:
        await update.message.reply_text(
            "Сначала выбери язык перевода:", reply_markup=_language_keyboard()
        )
        return

    language = LANGUAGES[lang_code]
    status_message = await update.message.reply_text("Слушаю...")

    with tempfile.TemporaryDirectory() as tmp_dir:
        tmp_path = Path(tmp_dir)
        oga_path = tmp_path / "voice.oga"
        mp3_path = tmp_path / "voice.mp3"
        ogg_path = tmp_path / "voice.ogg"

        voice_file = await context.bot.get_file(update.message.voice.file_id)
        await voice_file.download_to_drive(oga_path)

        russian_text = await asyncio.to_thread(transcribe, str(oga_path))
        if not russian_text:
            await status_message.edit_text("Не удалось распознать голосовое сообщение, попробуй ещё раз.")
            return

        await status_message.edit_text("Перевожу...")
        translated_text = await asyncio.to_thread(translate, russian_text, language)

        await update.message.reply_text(translated_text)

        await status_message.edit_text("Озвучиваю...")
        await synthesize_to_ogg(translated_text, language.tts_voice, str(mp3_path), str(ogg_path))

        with open(ogg_path, "rb") as voice_out:
            await update.message.reply_voice(voice_out)

        await status_message.delete()


def main() -> None:
    application = Application.builder().token(TELEGRAM_BOT_TOKEN).build()

    application.add_handler(CommandHandler("start", start))
    application.add_handler(CallbackQueryHandler(language_selected, pattern="^lang:"))
    application.add_handler(MessageHandler(filters.VOICE, handle_voice))

    application.run_polling()


if __name__ == "__main__":
    main()
