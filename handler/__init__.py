from aiogram import Router
from handler import start, about_us, phone, qayta_aloqa, ariza

router = Router()


def setup_message_router():
    router.include_router(start.router)
    router.include_router(about_us.router)
    router.include_router(phone.router)
    router.include_router(qayta_aloqa.router)
    router.include_router(ariza.router)

    return router