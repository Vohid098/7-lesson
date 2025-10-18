from aiogram import types, Router, F
from aiogram.filters import Command

from keyboard.default_keyboard import main_keyboard, about_keyboard

router = Router()
havas_video = "https://ik.imagekit.io/qve5v7bsa/video.mp4?updatedAt=1760416099254"


@router.message(F.text == '🏢 Biz haqimizda')
async def send_message(message: types.Message):
    await message.answer_video(havas_video,
                               caption="""🌠HAVAS

📌СЕТЬ ДИСКАУНТЕРОВ "У ДОМА"
Мы предлагаем нашим покупателям качественные продукты по выгодной цене. В наших магазинах представлены товары известных мировых и локальных брендов, а также товары собственного производства.""",
                               reply_markup=about_keyboard())