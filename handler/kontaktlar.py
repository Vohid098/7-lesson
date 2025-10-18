from aiogram import types, Router, F
from aiogram.filters import Command

from keyboard.default_keyboard import main_keyboard, about_keyboard

router = Router()
havas_photo = "https://avatars.mds.yandex.net/get-altay/5517598/2a0000017e48004414b6e0c72254abcd8bde/orig"


@router.message(F.text == '📞 Kontaktlar')
async def send_message(message: types.Message):
    await message.answer_video(havas_photo,
                               caption="""🤝Для связи:
☎️Контакты +998 71 205 95 95
📩Электронная почта havas_uz@mail.ru""",
                               reply_markup=main_keyboard())