from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

menu = ReplyKeyboardMarkup(resize_keyboard=True)

menu.add(
    KeyboardButton("🇺🇿 Uzbek"),
    KeyboardButton("🇬🇧 English")
)

menu.add(
    KeyboardButton("🇷🇺 Russian"),
    KeyboardButton("🇨🇳 Chinese")
)

menu.add(
    KeyboardButton("🎤 Voice Translate")
)