"""
Клавиатуры для Telegram-бота
"""
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from config import YANDEX_DISK_URL


def get_catalog_keyboard() -> InlineKeyboardMarkup:
    """
    Создает inline-клавиатуру с кнопкой "Открыть каталог"
    
    Returns:
        InlineKeyboardMarkup: Клавиатура с URL-кнопкой
    """
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="Открыть каталог",
                    url=YANDEX_DISK_URL
                )
            ]
        ]
    )
    
    return keyboard
