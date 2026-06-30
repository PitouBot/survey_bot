import sqlite3
from datetime import datetime

DB_PATH = "candidates.db"

def init_db():
    """Создаёт таблицу candidates, если её нет"""
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS candidates (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                full_name TEXT,
                age INTEGER,
                city TEXT,
                contacts TEXT,
                experience INTEGER,
                last_job TEXT,
                desired_position TEXT,
                salary INTEGER,
                skills TEXT,
                education TEXT,
                reason TEXT,
                resume_link TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        print("✅ База данных инициализирована")

def save_candidate(data: dict) -> int:
    """Сохраняет анкету в БД и возвращает ID записи"""
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.execute("""
            INSERT INTO candidates (
                full_name, age, city, contacts, experience, last_job,
                desired_position, salary, skills, education, reason, resume_link
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            data.get('full_name'),
            data.get('age'),
            data.get('city'),
            data.get('contacts'),
            data.get('experience'),
            data.get('last_job'),
            data.get('desired_position'),
            data.get('salary'),
            data.get('skills'),
            data.get('education'),
            data.get('reason'),
            data.get('resume_link')
        ))
        return cursor.lastrowid

def get_all_candidates(limit: int = 10) -> list:            # временно не используется
    """Возвращает последние limit анкет"""
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.execute("""
            SELECT id, full_name, age, city, desired_position, salary, created_at
            FROM candidates
            ORDER BY created_at DESC
            LIMIT ?
        """, (limit,))
        return cursor.fetchall()

def get_candidate_by_id(candidate_id: int) -> dict | None:
    """Возвращает полную анкету по ID"""
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.execute("""
            SELECT * FROM candidates WHERE id = ?
        """, (candidate_id,))
        row = cursor.fetchone()
        if row:
            columns = [description[0] for description in cursor.description]
            return dict(zip(columns, row))
        return None
    
def search_candidates_by_name(name: str) -> list:
    """Ищет анкеты по ФИО"""
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.execute("""
            SELECT id, full_name, age, city, desired_position, salary, created_at
            FROM candidates
            WHERE full_name = ? COLLATE NOCASE
            ORDER BY created_at DESC
        """, (name,))
        return cursor.fetchall()
    
def clear_table():
    """Удаляет все записи из указанной таблицы"""
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute(f"DELETE FROM candidates")
        conn.commit()