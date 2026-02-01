"""
Конфигурация Telegram-бота
"""
import os
from dotenv import load_dotenv

# Загрузка переменных окружения из .env файла
load_dotenv()

# Токен бота от @BotFather
BOT_TOKEN = os.getenv('BOT_TOKEN')

# ID закрытого канала администратора (формат: -100xxxxxxxxxx)
ADMIN_CHANNEL_ID = os.getenv('ADMIN_CHANNEL_ID')

# Ссылка на каталог на Яндекс.Диске
YANDEX_DISK_URL = os.getenv('YANDEX_DISK_URL')

# Проверка наличия обязательных переменных
if not BOT_TOKEN:
    raise ValueError("BOT_TOKEN не указан в переменных окружения!")
if not ADMIN_CHANNEL_ID:
    raise ValueError("ADMIN_CHANNEL_ID не указан в переменных окружения!")
if not YANDEX_DISK_URL:
    raise ValueError("YANDEX_DISK_URL не указан в переменных окружения!")
