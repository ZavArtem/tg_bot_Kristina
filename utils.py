"""
Вспомогательные функции
"""
from datetime import datetime


def get_current_date() -> str:
    """
    Возвращает текущую дату в формате ДД.ММ.ГГГГ
    
    Returns:
        str: Текущая дата
    """
    return datetime.now().strftime("%d.%m.%Y")


def format_user_info(first_name: str, username: str | None, user_id: int, date: str) -> str:
    """
    Форматирует информацию о пользователе для отправки в админ-канал
    
    Args:
        first_name: Имя пользователя
        username: Username пользователя (может быть None)
        user_id: Telegram ID пользователя
        date: Дата регистрации
    
    Returns:
        str: Отформатированное сообщение
    """
    # Обработка username
    username_display = f"@{username}" if username else "отсутствует"
    
    # Формирование сообщения
    message = (
        f"Новый пользователь:\n"
        f"👤 Имя: {first_name}\n"
        f"🔗 Username: {username_display}\n"
        f"🆔 ID: {user_id}\n"
        f"📅 Дата: {date}"
    )
    
    return message
