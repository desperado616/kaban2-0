"""
Конфигурация бота
"""
import os
from dotenv import load_dotenv

load_dotenv()

# Токен бота (получить у @BotFather)
BOT_TOKEN = os.getenv("BOT_TOKEN", "YOUR_BOT_TOKEN_HERE")

# Настройки игры
GAME_TITLE = "🐗 Приключения Кабана: Путь домой"
FARM_NAME = "Ферма 205"
