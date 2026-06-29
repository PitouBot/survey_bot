from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

main_menu = InlineKeyboardMarkup(inline_keyboard=[
    [
        InlineKeyboardButton(text="📝 Начать опрос", callback_data="start_survey")
    ],
    [
        InlineKeyboardButton(text="❓ Помощь", callback_data="help")
    ]
])

def get_step_keyboard(has_forward: bool = False):
    """Возвращает клавиатуру с кнопками Назад и Вперёд"""
    buttons = [
        [InlineKeyboardButton(text="🔙 Назад", callback_data="back_step")]      
    ]
    if has_forward:
        buttons[0].append(InlineKeyboardButton(text="🔜 Вперёд", callback_data="forward_step"))
    
    return InlineKeyboardMarkup(inline_keyboard=buttons)