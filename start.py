from aiogram import types
from keyboards.menu import menu

async def start_cmd(message: types.Message):
    text = (
        "🤖 AI Translator Bot\n\n"
        "Tilni tanlang:"
    )

    await message.answer(text, reply_markup=menu)