from aiogram import Router, F, types

from keyboard.default_keyboard import ariza_keyboard, glv_keyboard

geo="https://maps.google.com/maps?q=41.260334,69.168198&ll=41.260334,69.168198&z=16"

router = Router()

@router.message(F.text == "💼 Ariza qoldiring")
async def send_message(message: types.Message):
    await message.answer("Ariza qoldiring",
                         reply_markup=ariza_keyboard())


# noinspection PyArgumentList
@router.message(F.text == "Главный офис")
async def send_message(message: types.Message):
    await message.answer_location(geo,
                                  caption="💼 Выберите интересующую Вас вакансию",
                         reply_markup=glv_keyboard())
