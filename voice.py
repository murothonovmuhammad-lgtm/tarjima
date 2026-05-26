from aiogram import types
from gtts import gTTS

async def voice_translate(message: types.Message):
    text = message.text

    tts = gTTS(text=text, lang='en')

    tts.save("voice.mp3")

    audio = open("voice.mp3", "rb")

    await message.answer_voice(audio)