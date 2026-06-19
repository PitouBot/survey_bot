from aiogram.fsm.state import State, StatesGroup

class SurveyForm(StatesGroup):
    full_name = State()
    age = State()
    city = State()
    contacts = State()
    experience = State()
    last_job = State()
    desired_position = State()
    salary = State()
    skills = State()
    education = State()
    reason = State()
    resume_link = State()