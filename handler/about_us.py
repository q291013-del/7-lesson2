from aiogram import types, Router, F

from keyboard.default_keyboard import main_keyboard, about_keyboard, geo_keyboard

router = Router()
havas_video = "https://ik.imagekit.io/qve5v7bsa/video.mp4?updatedAt=1760416099254"


@router.message(F.text == '🏢 Biz haqimizda')
async def send_message(message: types.Message):
    await message.answer_video(havas_video,
                               caption="""🌠HAVAS

📌СЕТЬ ДИСКАУНТЕРОВ "У ДОМА"
Мы предлагаем нашим покупателям качественные продукты по выгодной цене. В наших магазинах представлены товары известных мировых и локальных брендов, а также товары собственного производства.""",
                               reply_markup=about_keyboard())


@router.message(F.text == '🔙Назад')
async def send_message(message: types.Message):
    await message.answer("siz orqaga qayitiz",
                         reply_markup=main_keyboard())

@router.message(F.text == '🔰 Дискаунтер — это')
async def send_message(message: types.Message):
    await message.answer("""Дискаунтер — это выгодный для потребителей формат магазинов, в котором продаются товары по цене ниже обычной

В дискаунтере низкие цены достигаются за счет снижения издержек, многофункциональности персонала и лучших условий с поставщиками

Для удобства посетителей, ассортимент подбирается таким образом, что на полках всегда можно найти все самое необходимое

Сеть дискаунтеров Havas еще удобна и тем, что расположена рядом с потребителями. Можно совершать выгодные покупки недалеко от дома""")

@router.message(F.text == '📍 Ближайший Филиал')
async def send_message(message: types.Message):
    await message.answer("Энг яқин филиални топиш учун жойлашувингизни юборинг",
            replymarkup=geo_keyboard())