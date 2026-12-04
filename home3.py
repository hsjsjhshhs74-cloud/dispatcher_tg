import asyncio
import os
from aiogram import Bot, Dispatcher, Router, F
from aiogram.filters import Command
from aiogram.types import Message
from dotenv import load_dotenv

load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")

feedback_router = Router()


@feedback_router.message(F.text.lower().startswith("отзыв:"))
async def handle_feedback(message: Message):
    feedback_text = message.text[6:].strip()

    if not feedback_text:
        await message.answer(
            "Вы не написали текст отзыва. Пример: отзыв: всё супер!"
        )
        return

    await message.answer(f"✅ Ваш отзыв принят!\nТекст: {feedback_text}")


@feedback_router.message(F.text.lower().contains("спасибо"))
async def handle_thanks(message: Message):
    await message.answer("Пожалуйста! Рады стараться 😊")


dp = Dispatcher()


@dp.message(Command("help"))
async def cmd_help(message: Message):
    await message.answer(
        "Справка:\n"
        "- Напишите 'отзыв: ваш текст', чтобы оставить отзыв.\n"
        "- Напишите 'спасибо', чтобы поблагодарить нас."
    )


@dp.message()
async def echo_all(message: Message):
    await message.answer(
        "Я получил ваше сообщение, но не понял его. Введите /help."
    )


async def main():
    bot = Bot(token=BOT_TOKEN)
    dp.include_router(feedback_router)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())

