import asyncio
import os
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher, F, types
from aiogram.filters import CommandStart
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

load_dotenv()
bot = Bot(token=os.getenv("BOT_TOKEN"))
dp = Dispatcher()

COURSES = {
    "course_python": "🐍 Python-разработчик\n\nИзучение основ Python, ООП и создание Telegram-ботов.",
    "course_web": "🌐 Веб-разработка\n\nHTML, CSS, JavaScript и создание современных сайтов.",
    "course_design": "🎨 UX/UI Дизайн\n\nПроектирование удобных интерфейсов в Figma.",
    "course_data": "📊 Аналитика данных\n\nРабота с SQL, Excel и Python для анализа данных."
}

main_menu = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="📚 Курсы", callback_data="courses")],
    [InlineKeyboardButton(text="📅 Расписание", callback_data="schedule")],
    [InlineKeyboardButton(text="👨‍🏫 Преподаватели", callback_data="teachers")],
    [InlineKeyboardButton(text="📞 Контакты", callback_data="contacts")]
])

back_menu = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="⬅️ В меню", callback_data="main_menu")]
])

courses_menu = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="🐍 Python-разработчик", callback_data="course_python")],
    [InlineKeyboardButton(text="🌐 Веб-разработка", callback_data="course_web")],
    [InlineKeyboardButton(text="🎨 UX/UI Дизайн", callback_data="course_design")],
    [InlineKeyboardButton(text="📊 Аналитика данных", callback_data="course_data")],
    [InlineKeyboardButton(text="⬅️ В меню", callback_data="main_menu")]
])

back_courses = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="⬅️ К курсам", callback_data="courses")]
])

@dp.message(CommandStart())
async def start(message: types.Message):
    await message.answer("Добро пожаловать! Выберите раздел:", reply_markup=main_menu)

@dp.callback_query(F.data == "main_menu")
async def show_main_menu(callback: types.CallbackQuery):
    await callback.message.edit_text("Главное меню. Выберите раздел:", reply_markup=main_menu)
    await callback.answer()

@dp.callback_query(F.data == "courses")
async def show_courses(callback: types.CallbackQuery):
    await callback.message.edit_text("Выберите курс:", reply_markup=courses_menu)
    await callback.answer()

@dp.callback_query(F.data.startswith("course_"))
async def show_course_info(callback: types.CallbackQuery):
    text = COURSES.get(callback.data)
    if text:
        await callback.message.edit_text(text, reply_markup=back_courses)
        await callback.answer()
    else:
        await callback.answer("Действие не найдено", show_alert=True)

@dp.callback_query(F.data == "schedule")
async def show_schedule(callback: types.CallbackQuery):
    text = "📅 Расписание:\n\nПн, Ср, Пт — 19:00\nВт, Чт — 19:00\nСб — 12:00"
    await callback.message.edit_text(text, reply_markup=back_menu)
    await callback.answer()

@dp.callback_query(F.data == "teachers")
async def show_teachers(callback: types.CallbackQuery):
    text = "👨‍🏫 Преподаватели:\n\nОсорбаев Нурмухамед — Python\nЕлена Владимирована — Дизайн\nНеллиель ту Одельшванк — Веб"
    await callback.message.edit_text(text, reply_markup=back_menu)
    await callback.answer()

@dp.callback_query(F.data == "contacts")
async def show_contacts(callback: types.CallbackQuery):
    await callback.answer("Напишите нам: @support_bot", show_alert=True)

@dp.callback_query()
async def unknown_callback(callback: types.CallbackQuery):
    await callback.answer("Действие не найдено", show_alert=True)

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
