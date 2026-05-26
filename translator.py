from deep_translator import GoogleTranslator

langs = {
    "🇺🇿 Uzbek": "uz",
    "🇬🇧 English": "en",
    "🇷🇺 Russian": "ru",
    "🇨🇳 Chinese": "zh-CN"
}

def translate_text(text, lang):
    return GoogleTranslator(
        source='auto',
        target=lang
    ).translate(text)