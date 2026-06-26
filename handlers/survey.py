import logging
from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext
from states import SurveyForm
from keyboards import main_menu, step_keyboard
from database import save_candidate 

router = Router()
logger = logging.getLogger(__name__) 

# === СЛОВАРИ ДЛЯ НАВИГАЦИИ ===
PREV_STATE = {
    SurveyForm.age: SurveyForm.full_name,
    SurveyForm.city: SurveyForm.age,
    SurveyForm.contacts: SurveyForm.city,
    SurveyForm.experience: SurveyForm.contacts,
    SurveyForm.last_job: SurveyForm.experience,
    SurveyForm.desired_position: SurveyForm.last_job,
    SurveyForm.salary: SurveyForm.desired_position,
    SurveyForm.skills: SurveyForm.salary,
    SurveyForm.education: SurveyForm.skills,
    SurveyForm.reason: SurveyForm.education,
    SurveyForm.resume_link: SurveyForm.reason,
}

STEP_MESSAGES = {
    SurveyForm.full_name: "Введите ваше ФИО:",
    SurveyForm.age: "Введите ваш возраст:",
    SurveyForm.city: "Введите ваш родной город:",
    SurveyForm.contacts: "Введите ваши контакты (телефон или Telegram):",
    SurveyForm.experience: "Введите ваш стаж работы (в годах):",
    SurveyForm.last_job: "Введите ваше последнее место работы:",
    SurveyForm.desired_position: "Введите желаемую должность:",
    SurveyForm.salary: "Введите ожидаемую зарплату (в рублях):",
    SurveyForm.skills: "Введите ваши сильные качества (через запятую):",
    SurveyForm.education: "Введите ваше образование (ВУЗ, специальность):",
    SurveyForm.reason: "Введите причину смены работы:",
    SurveyForm.resume_link: "Вставьте ссылку на резюме (или напишите 'нет'):",
}

# === НАЧАЛО ОПРОСА (кнопка) ===
@router.callback_query(F.data == "start_survey")
async def start_survey(callback: CallbackQuery, state: FSMContext):
    await callback.answer()
    await state.set_state(SurveyForm.full_name)
    logger.info(f"Состояние установлено: {await state.get_state()}") 
    await callback.message.edit_text(
        "📝 Введите ваше ФИО:",
        reply_markup=step_keyboard
    )


# === ОБРАБОТЧИКИ ДЛЯ КАЖДОГО ШАГА ===
@router.message(SurveyForm.full_name)
async def get_full_name(message: Message, state: FSMContext):
    if not message.text.strip():
        await message.answer("❌ ФИО не может быть пустым. Введите снова:")
        return
    await state.update_data(full_name=message.text.strip())
    await state.set_state(SurveyForm.age)
    logger.info(f"Состояние установлено: {await state.get_state()}") 
    await message.answer(
        "📝 Введите ваш возраст:",
        reply_markup=step_keyboard
    )


@router.message(SurveyForm.age)
async def get_age(message: Message, state: FSMContext):
    try:
        age = int(message.text.strip())
        if age < 14 or age > 100:
            raise ValueError
        await state.update_data(age=age)
        await state.set_state(SurveyForm.city)
        logger.info(f"Состояние установлено: {await state.get_state()}") 
        await message.answer(
            "📝 Введите ваш родной город:",
            reply_markup=step_keyboard
        )
    except ValueError:
        await message.answer("❌ Введите корректный возраст (число от 14 до 100):")
    

@router.message(SurveyForm.city)
async def get_city(message: Message, state: FSMContext):
    if not message.text.strip():
        await message.answer("❌ Город не может быть пустым. Введите снова:")
        return
    await state.update_data(city=message.text.strip())
    await state.set_state(SurveyForm.contacts)
    logger.info(f"Состояние установлено: {await state.get_state()}") 
    await message.answer(
        "📝 Введите ваши контакты (телефон или Telegram):",
        reply_markup=step_keyboard
    )


@router.message(SurveyForm.contacts)
async def get_contacts(message: Message, state: FSMContext):
    if not message.text.strip():
        await message.answer("❌ Контакты не могут быть пустыми. Введите снова:")
        return
    await state.update_data(contacts=message.text.strip())
    await state.set_state(SurveyForm.experience)
    logger.info(f"Состояние установлено: {await state.get_state()}")
    await message.answer(
        "📝 Введите ваш стаж работы (в годах):",
        reply_markup=step_keyboard
    )


@router.message(SurveyForm.experience)
async def get_experience(message: Message, state: FSMContext):
    try:
        experience = int(message.text.strip())
        if experience < 0 or experience > 60:
            raise ValueError
        await state.update_data(experience=experience)
        await state.set_state(SurveyForm.last_job)
        logger.info(f"Состояние установлено: {await state.get_state()}")
        await message.answer(
            "📝 Введите ваше последнее место работы:",
            reply_markup=step_keyboard
        )
    except ValueError:
        await message.answer("❌ Введите корректный стаж (число от 0 до 60):")


@router.message(SurveyForm.last_job)
async def get_last_job(message: Message, state: FSMContext):
    if not message.text.strip():
        await message.answer("❌ Поле не может быть пустым. Введите снова:")
        return
    await state.update_data(last_job=message.text.strip())
    await state.set_state(SurveyForm.desired_position)
    logger.info(f"Состояние установлено: {await state.get_state()}")
    await message.answer(
        "📝 Введите желаемую должность:",
        reply_markup=step_keyboard
    )


@router.message(SurveyForm.desired_position)
async def get_desired_position(message: Message, state: FSMContext):
    if not message.text.strip():
        await message.answer("❌ Поле не может быть пустым. Введите снова:")
        return
    await state.update_data(desired_position=message.text.strip())
    await state.set_state(SurveyForm.salary)
    logger.info(f"Состояние установлено: {await state.get_state()}")
    await message.answer(
        "📝 Введите ожидаемую зарплату (в рублях):",
        reply_markup=step_keyboard
    )


@router.message(SurveyForm.salary)
async def get_salary(message: Message, state: FSMContext):
    try:
        salary = int(message.text.strip())
        if salary <= 0:
            raise ValueError
        await state.update_data(salary=salary)
        await state.set_state(SurveyForm.skills)
        logger.info(f"Состояние установлено: {await state.get_state()}")
        await message.answer(
            "📝 Введите ваши сильные качества (через запятую):",
            reply_markup=step_keyboard
        )
    except ValueError:
        await message.answer("❌ Введите корректную зарплату (число больше 0):")


@router.message(SurveyForm.skills)
async def get_skills(message: Message, state: FSMContext):
    if not message.text.strip():
        await message.answer("❌ Поле не может быть пустым. Введите снова:")
        return
    await state.update_data(skills=message.text.strip())
    await state.set_state(SurveyForm.education)
    logger.info(f"Состояние установлено: {await state.get_state()}")
    await message.answer(
        "📝 Введите ваше образование (ВУЗ, специальность):",
        reply_markup=step_keyboard
    )


@router.message(SurveyForm.education)
async def get_education(message: Message, state: FSMContext):
    if not message.text.strip():
        await message.answer("❌ Поле не может быть пустым. Введите снова:")
        return
    await state.update_data(education=message.text.strip())
    await state.set_state(SurveyForm.reason)
    logger.info(f"Состояние установлено: {await state.get_state()}")
    await message.answer(
        "📝 Введите причину смены работы:",
        reply_markup=step_keyboard
    )


@router.message(SurveyForm.reason)
async def get_reason(message: Message, state: FSMContext):
    if not message.text.strip():
        await message.answer("❌ Поле не может быть пустым. Введите снова:")
        return
    await state.update_data(reason=message.text.strip())
    await state.set_state(SurveyForm.resume_link)
    logger.info(f"Состояние установлено: {await state.get_state()}")
    await message.answer(
        "📝 Вставьте ссылку на резюме (или напишите 'нет'):",
        reply_markup=step_keyboard
    )


@router.message(SurveyForm.resume_link)
async def get_resume_link(message: Message, state: FSMContext):
    resume_link = message.text.strip()
    if resume_link.lower() in ["нет", "пропустить", "skip", "no", "-", ""]:
        resume_link = None
    
    await state.update_data(resume_link=resume_link)
    
    # Получаем все данные
    data = await state.get_data()
    logger.info(f"Все данные были успешно получены:\n {data}")
    
    candidate_id = save_candidate(data)
    
    # Показываем результат
    await message.answer(
        f"✅ Анкета сохранена!\n\n"
        f"📋 ФИО: {data.get('full_name')}\n"
        f"📅 Возраст: {data.get('age')}\n"
        f"🌍 Город: {data.get('city')}\n"
        f"📞 Контакты: {data.get('contacts')}\n"
        f"💼 Стаж: {data.get('experience')} лет\n"
        f"🏢 Последнее место: {data.get('last_job')}\n"
        f"🎯 Должность: {data.get('desired_position')}\n"
        f"💰 Зарплата: {data.get('salary')} ₽\n"
        f"⭐ Качества: {data.get('skills')}\n"
        f"🎓 Образование: {data.get('education')}\n"
        f"🔄 Причина: {data.get('reason')}\n"
        f"📎 Резюме: {data.get('resume_link') or 'Не указано'}",
        reply_markup=main_menu
    )
    
    await state.clear()


# === НАВИГАЦИЯ: НАЗАД ===
@router.callback_query(F.data == "back_step")
async def back_step(callback: CallbackQuery, state: FSMContext):
    await callback.answer()
    
    current_state = await state.get_state()
    if current_state is None:   
        await callback.message.edit_text("❌ Нет шага для возврата")
        return
    
    prev_state = PREV_STATE.get(current_state)
    if prev_state is None:
        await callback.message.edit_text("❌ Это первый шаг, назад нельзя")
        return
        
    await state.set_state(prev_state)

    data = await state.get_data()
    prev_answer = data.get(prev_state.state.split(':')[-1])
    print(prev_answer)

    msg = f"📝 {STEP_MESSAGES[prev_state]}"
    if prev_answer:
        msg += f"\n\n📌 Твой предыдущий ответ: {prev_answer}"

 
       
    await callback.message.edit_text(msg, reply_markup=step_keyboard)



# === ПОМОЩЬ (кнопка) ===
@router.callback_query(F.data == "help")
async def show_help(callback: CallbackQuery):
    await callback.answer()
    await callback.message.edit_text(
        "📋 *Справка*\n\n"
        "📝 Нажми 'Начать опрос', чтобы заполнить анкету.\n"
        "Бот задаст 12 вопросов о вас и сохранит данные.\n\n"
        "✅ После заполнения анкета попадёт в базу данных.\n"
        "❌ Если ошибся — используй кнопку 'Назад'.",
        parse_mode="Markdown",
        reply_markup=main_menu
    )




