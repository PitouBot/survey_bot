import logging
from aiogram import Router, F
from aiogram.types import CallbackQuery
from keyboards import main_menu

router = Router()
logger = logging.getLogger(__name__) 


@router.callback_query(F.data == "help")
async def show_help(callback: CallbackQuery):
    await callback.answer()
    await callback.message.edit_text(
        "📋 *Справка*\n\n"
        "📝 Нажми 'Начать опрос', чтобы заполнить анкету.\n"
        "Бот задаст 12 вопросов о вас и сохранит данные.\n\n"
        "Если ошибся — используй кнопку '🔙Назад' чтобы вернуться к нужному шагу и исправить его.\n"
        "Нажимай '🔜Вперед' чтобы вернуться к шагу где ты остановился, заодно перепроверив всю введенную ранее информацию'.",
        parse_mode="Markdown",
        reply_markup=main_menu
    )