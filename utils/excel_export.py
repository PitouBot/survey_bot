import io
from datetime import datetime
from openpyxl import Workbook
from database import get_all_candidates


def export_candidates_to_excel(limit: int = 100) -> bytes:
    """Экспортирует анкеты в Excel-файл"""
    candidates = get_all_candidates(limit)
    
    wb = Workbook()
    ws = wb.active
    ws.title = "Анкеты"
    
    # Заголовки (короткие и понятные)
    headers = ["ID", "ФИО", "Возраст", "Город", "Должность", "Зарплата", "Дата"]
    
    # Записываем заголовки
    for col, header in enumerate(headers, 1):
        ws.cell(row=1, column=col, value=header)
    
    # Записываем данные
    for row_idx, row in enumerate(candidates, 2):
        for col_idx, value in enumerate(row, 1):
            ws.cell(row=row_idx, column=col_idx, value=value)
    
    # Сохраняем в байты
    output = io.BytesIO()
    wb.save(output)
    output.seek(0)
    return output.getvalue()