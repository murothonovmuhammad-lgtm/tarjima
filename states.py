from aiogram.dispatcher.filters.state import State, StatesGroup

class TranslateState(StatesGroup):
    choosing_language = State()