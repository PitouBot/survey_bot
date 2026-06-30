import logging
from datetime import datetime
from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message, FSInputFile
from aiogram.fsm.context import FSMContext
from config import ADMINS
from database import get_candidate_by_id, search_candidates_by_name, clear_table
from utils import export_candidates_to_excel

logger = logging.getLogger(__name__)
router = Router()


# === ВСПОМОГАТЕЛЬНАЯ ФУНКЦИЯ ===
async def check_admin(message: Message) -> bool:
    """Проверяет, является ли пользователь администратором"""
    if message.from_user.id not in ADMINS:
        await message.answer("⛔ У вас нет прав на эту команду")
        return False
    return True


# === ПОЛУЧИТЬ ВСЕ АНКЕТЫ В EXCEL ===
@router.message(Command("export"))
async def cmd_export(message: Message):
    if not await check_admin(message):
        return
    
    try:
        # Показываем «печатает...»
        await message.bot.send_chat_action(message.chat.id, "upload_document")
        
        # Экспортируем в Excel
        excel_data = export_candidates_to_excel(limit=100)
        
        # Сохраняем временный файл
        filename = f"candidates_{datetime.now().strftime('%Y-%m-%d')}.xlsx"
        with open(filename, "wb") as f:
            f.write(excel_data)
        
        # Отправляем файл
        await message.answer_document(
            FSInputFile(filename),
            caption=f"📊 Анкеты кандидатов\n\nСгенерировано: {datetime.now().strftime('%d.%m.%Y %H:%M')}"
        )
        
        # Удаляем временный файл
        import os
        os.remove(filename)
        
    except Exception as e:
        logger.error(f"Ошибка экспорта: {e}")
        await message.answer("❌ Ошибка при создании Excel-файла")


# === ПОИСК ПО ID ===
@router.message(Command("find_id"))
async def cmd_find_by_id(message: Message):
    if not await check_admin(message):
        return
    
    parts = message.text.split()
    if len(parts) != 2:
        await message.answer(
            "❌ Используйте: /find_id 5\n\n"
            "Где 5 — ID анкеты"
        )
        return
    
    try:
        candidate_id = int(parts[1])
    except ValueError:
        await message.answer("❌ ID должен быть числом")
        return
    
    data = get_candidate_by_id(candidate_id)
    
    if data is None:
        await message.answer(f"❌ Анкета с ID {candidate_id} не найдена")
        return
    
    # Форматируем ответ
    text = (
        f"📋 *Анкета #{data['id']}*\n\n"
        f"👤 ФИО: {data['full_name']}\n"
        f"📅 Возраст: {data['age']}\n"
        f"🌍 Город: {data['city']}\n"
        f"📞 Контакты: {data['contacts']}\n"
        f"💼 Стаж: {data['experience']} лет\n"
        f"🏢 Последнее место: {data['last_job']}\n"
        f"🎯 Должность: {data['desired_position']}\n"
        f"💰 Зарплата: {data['salary']} ₽\n"
        f"⭐ Качества: {data['skills']}\n"
        f"🎓 Образование: {data['education']}\n"
        f"🔄 Причина: {data['reason']}\n"
        f"📎 Резюме: {data['resume_link'] or 'Не указано'}\n"
        f"📅 Дата: {data['created_at']}"
    )
    
    await message.answer(text, parse_mode="Markdown")


# === ПОИСК ПО ФИО ===
@router.message(Command("find_name"))
async def cmd_find_by_name(message: Message):
    if not await check_admin(message):
        return
    
    name = message.text.replace("/find_name", "", 1).strip()
    
    if not name:
        await message.answer(
            "❌ Используйте: /find_name Иванов Алексей Петрович\n\n"
            "Бот найдёт анкеты, содержащие 'Иванов Алексей Петрович' в ФИО"
        )
        return
    
    # Функция поиска по имени (нужно добавить в database/db.py)
    results = search_candidates_by_name(name)
    
    if not results:
        await message.answer(f"❌ Анкета с фио '{name}' не найдена")
        return
    text = ""
    for row in results:
        text += f"ID: {row[0]} | {row[1]} | {row[2]} лет | {row[3]}\n"
    
    await message.answer(text, parse_mode="Markdown")


@router.message(Command('del_table'))
async def delete_table(message: Message):
    if not await check_admin(message):
        return
    
    clear_table()
    await message.answer("База данных была очищена от всех записей")
    logger.info("База данных очищена")

