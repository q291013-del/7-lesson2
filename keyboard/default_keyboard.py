from aiogram.types import ReplyKeyboardMarkup, KeyboardButton


def main_keyboard():
    button = KeyboardButton(text="🏢 Biz haqimizda")
    button2 = KeyboardButton(text="💼 Ariza qoldiring")
    button3 = KeyboardButton(text="📞 Kontaktlar")
    button4 = KeyboardButton(text="💬 Qayta aloqa")
    button5 = KeyboardButton(text="🇷🇺/🇺🇿 Изменить язык")
    rkm = ReplyKeyboardMarkup(
        keyboard=[
            [button],
            [button2],
            [button3, button4],
            [button5],
        ],
        resize_keyboard=True
    )
    return rkm


def about_keyboard():
    button = KeyboardButton(text="🔰 Дискаунтер — это")
    button2 = KeyboardButton(text="📍 Ближайший Филиал")
    button3 = KeyboardButton(text="🔙Назад")
    rkm = ReplyKeyboardMarkup(
        keyboard=[
            [button, button2],
            [button3]
        ],
        resize_keyboard=True
    )
    return rkm



def ariza_keyboard():
        button1 = KeyboardButton(text="Главный офис")
        button2 = KeyboardButton(text="Сырдарья")
        button3 = KeyboardButton(text="Toshkent")
        button4 = KeyboardButton(text="Toshkent viloyati")
        button5 = KeyboardButton(text="🌐 bosh menyu")
        button6 = KeyboardButton(text="⬅️ orqaga")

        rkm = ReplyKeyboardMarkup(
            keyboard=[
                [button1, button3],
                [button2, button4],
                [button5, button6]
            ],
            resize_keyboard=True
        )
        return rkm


def geo_keyboard():
    button = KeyboardButton(text="📍 Отправить геопазицию")
    button2 = KeyboardButton(text="🏠 Главной меню")


    rkm = ReplyKeyboardMarkup(
        keyboard=[
            [button],
            [button2]

        ],
        resize_keyboard=True
    )
    return rkm

def glv_keyboard():
    button = KeyboardButton(text="Главный офис")
    button2 = KeyboardButton(text="Главное меню")
    button3 = KeyboardButton(text="Назад")


    rkm = ReplyKeyboardMarkup(
        keyboard=[
            [button],
            [button2, button3]

        ],
        resize_keyboard=True
    )
    return rkm