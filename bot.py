from aiogram import Bot, Dispatcher, executor, types
from config import BOT_TOKEN

from handlers.start import start_cmd
from handlers.translate import (
    choose_language,
    text_translate
)

from handlers.voice import voice_translate

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher(bot)

dp.register_message_handler(
    start_cmd,
    commands=['start']
)

dp.register_message_handler(
    choose_language
)

dp.register_message_handler(
    voice_translate,
    lambda message: message.text == "🎤 Voice Translate"
)

dp.register_message_handler(
    text_translate
)

if __name__ == "__main__":
    executor.start_polling(
        dp,
        skip_updates=True
    )