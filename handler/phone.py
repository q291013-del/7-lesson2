from aiogram import types, Router, F
from aiogram.filters import Command

from keyboard.default_keyboard import main_keyboard, about_keyboard
from keyboard.inline_keyboard import media_inline_keyboard

router = Router()
logo_havas="https://havasfood.uz/wp-content/uploads/2025/05/photo_2025-05-19_12-42-31.jpg"

@router.message(F.text == "📞 Kontaktlar")
async def send_message(message: types.Message):
    await message.answer_photo(logo_havas,
                               caption="""🤝Для связи:
☎️Контакты +998 71 205 95 95
📩Электронная почта havas_uz@mail.ru""",
                               reply_markup=media_inline_keyboard())
