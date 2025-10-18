from aiogram import Router
from handler import start, about_us, kontaktlar, qayta_aloqa

router = Router()


def setup_message_router():
    router.include_router(start.router)
    router.include_router(about_us.router)
    router.include_router(kontaktlar.router)
    router.include_router(qayta_aloqa.router)
    return router