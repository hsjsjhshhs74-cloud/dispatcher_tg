import asyncio
import logging
import os
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv("BOT_TOKEN")

if not TOKEN:
    raise ValueError("Токен не найден! Проверьте файл .env")

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    await message.answer(
        "Привет! Я учебный бот.\n"
        "Доступные команды:\n"
        "/about — узнать о боте\n"
        "/contact — связаться с разработчиком"
    )

@dp.message(Command("about"))
async def cmd_about(message: types.Message):
    await message.answer(
        "🤖 <b>О боте:</b>\n"
        "Этот бот создан в рамках выполнения домашнего задания.\n"
        "Он написан на Python с использованием библиотеки aiogram 3.",
        parse_mode="HTML"
    )

@dp.message(Command("contact"))
async def cmd_contact(message: types.Message):
    await message.answer(
        "📬 <b>Контакты для связи:</b>\n"
        "Telegram: @ваш_никнейм\n"
        "Email: example@mail.com",
        parse_mode="HTML"
    )

async def main():
    logging.basicConfig(level=logging.INFO)
    print("Бот запущен и готов к работе...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
