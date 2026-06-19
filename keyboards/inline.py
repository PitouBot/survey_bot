from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

main_menu = InlineKeyboardMarkup(inline_keyboard=[
    [
        InlineKeyboardButton(text="📝 Начать опрос", callback_data="start_survey")
    ],
    [
        InlineKeyboardButton(text="❓ Помощь", callback_data="help")
    ]
])

step_keyboard = InlineKeyboardMarkup(inline_keyboard=[
    [
        InlineKeyboardButton(text="🔙 Назад", callback_data="back_step"),
        InlineKeyboardButton(text="🔄 Пройти шаг заново", callback_data="redo_step")
    ]
])