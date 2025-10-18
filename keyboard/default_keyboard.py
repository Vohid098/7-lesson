from aiogram.types import ReplyKeyboardMarkup, KeyboardButton


def main_keyboard():
    button = KeyboardButton(text="🏢 Biz haqimizda")
    button2 = KeyboardButton(text="💼 Ariza qoldiring")
    button3 = KeyboardButton(text="📞 Kontaktlar")
    button4 = KeyboardButton(text="💬 Qayta aloqa")
    button5 = KeyboardButton(text="🇷🇺/🇺🇿 Tilni o'zgartirish")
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
    button2 = KeyboardButton(text="📍Ближайший Филиал")
    button3 = KeyboardButton(text="🔙Назад")
    rkm = ReplyKeyboardMarkup(
        keyboard=[
            [button, button2],
            [button3]
        ],
        resize_keyboard=True
    )
    return rkm

def til_keyboard():
    button = KeyboardButton(text="🇺🇿 O'zbek tili")
    button2 = KeyboardButton(text="🇷🇺 Rus tili")
    button3 = KeyboardButton(text="🔙Назад")
    rkm = ReplyKeyboardMarkup(
        keyboard=[
            [button, button2],
            [button3]
        ],
        resize_keyboard=True
    )
    return rkm

