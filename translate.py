from aiogram import types
from utils.translator import translate_text, langs

selected_language = {}

async def choose_language(message: types.Message):
    if message.text in langs:
        selected_language[message.from_user.id] = langs[message.text]

        await message.answer(
            f"✅ Til tanlandi: {message.text}\n\n"
            "Endi matn yuboring."
        )

async def text_translate(message: types.Message):
    user_id = message.from_user.id

    if user_id not in selected_language:
        await message.answer("⚠️ Avval til tanlang.")
        return

    lang = selected_language[user_id]

    translated = translate_text(message.text, lang)

    await message.answer(
        f"🌍 Tarjima:\n\n{translated}"
    )