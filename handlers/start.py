"""
Стартовые хендлеры
"""
from aiogram import Router, F
from aiogram.filters import CommandStart
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext

from states import GameStates
from keyboards import get_start_keyboard
from config import GAME_TITLE

router = Router()


@router.message(CommandStart())
async def cmd_start(message: Message, state: FSMContext):
    """Обработка команды /start"""
    await state.set_state(GameStates.menu)
    
    welcome_text = f"""
🌲 Добро пожаловать в {GAME_TITLE}! 🌲

Ты — антропоморфный Кабан, который заблудился в огромном лесу.
Твоя цель — найти дорогу домой на Ферму 205.

В пути тебя ждут:
🦊 Встречи с лесными обитателями
👥 Знакомства с путниками
💭 Выборы, которые изменят твою судьбу
🏡 И, возможно, дорога домой...

Готов начать приключение?
"""
    
    await message.answer(
        welcome_text,
        reply_markup=get_start_keyboard()
    )


@router.callback_query(F.data == "about")
async def about_game(callback: CallbackQuery):
    """Информация об игре"""
    about_text = """
📖 О игре:

Это текстовая приключенческая игра в жанре интерактивной истории.
Твои выборы влияют на развитие сюжета.

⚠️ Игра использует MemoryStorage - прогресс не сохраняется при перезапуске бота.

Создано с ❤️ на aiogram 3.x
"""
    await callback.message.edit_text(
        about_text,
        reply_markup=get_start_keyboard()
    )
    await callback.answer()
