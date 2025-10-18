from aiogram import types, Router, F
from aiogram.filters import Command

from keyboard.default_keyboard import main_keyboard, about_keyboard

router = Router()
havas_photo = "https://avatars.mds.yandex.net/get-altay/5517598/2a0000017e48004414b6e0c72254abcd8bde/orig"


@router.message(F.text == '💬 Qayta aloqa')
async def send_message(message: types.Message):
    await message.answer("siz yozing biz aloqaga chiqamiz",
                               reply_markup=about_keyboard())