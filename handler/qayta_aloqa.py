from aiogram import Router, F, types

from keyboard.default_keyboard import main_keyboard

router = Router()


@router.message(F.text == '💬 Qayta aloqa')
async def send_message(message: types.Message):
    await message.answer("qanday yordam bera olamand",
                         reply_markup=main_keyboard())
