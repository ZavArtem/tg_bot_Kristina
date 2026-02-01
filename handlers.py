"""
Обработчики команд бота
"""
import logging
from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message
from aiogram import Bot

from config import ADMIN_CHANNEL_ID
from keyboards import get_catalog_keyboard
from utils import get_current_date, format_user_info

# Настройка логирования
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Создание роутера для обработчиков
router = Router()


@router.message(CommandStart())
async def cmd_start(message: Message, bot: Bot):
    """
    Обработчик команды /start
    
    Выполняет:
    1. Получение данных пользователя
    2. Отправку данных в админ-канал
    3. Отправку приветственного сообщения пользователю с кнопкой каталога
    
    Args:
        message: Объект сообщения от пользователя
        bot: Объект бота для отправки сообщений
    """
    # Получение данных пользователя
    user = message.from_user
    first_name = user.first_name
    username = user.username
    user_id = user.id
    current_date = get_current_date()
    
    # Формирование сообщения для админ-канала
    admin_message = format_user_info(
        first_name=first_name,
        username=username,
        user_id=user_id,
        date=current_date
    )
    
    # Отправка данных в админ-канал
    try:
        await bot.send_message(
            chat_id=ADMIN_CHANNEL_ID,
            text=admin_message
        )
        logger.info(f"Данные пользователя {user_id} отправлены в админ-канал")
    except Exception as e:
        logger.error(f"Ошибка отправки в админ-канал: {e}")
    
    # Текст приветственного сообщения
    welcome_text = (
        "Привет! 💖\n"
        "Спасибо за интерес к моему каталогу.\n\n"
        "Нажми кнопку ниже, чтобы посмотреть все товары 👇"
    )
    
    # Отправка приветственного сообщения пользователю
    await message.answer(
        text=welcome_text,
        reply_markup=get_catalog_keyboard()
    )
    
    logger.info(f"Приветственное сообщение отправлено пользователю {user_id}")
