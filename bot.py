import asyncio

from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import Message, WebAppInfo
from aiogram.utils.keyboard import InlineKeyboardBuilder

from config import load_config, Config

import routes


config: Config = load_config()

bot = Bot(token=config.bot.token)
dp = Dispatcher()


def kb_web_app():
    kb = InlineKeyboardBuilder()
    kb.button(
        text="Подключиться",
        web_app=WebAppInfo(
            url=f"{config.bot.web_app_url}/{routes.BOT_WEB_APP_ENDPOINT}?subscription_url={config.bot.subscription_url}"
        ),
    )
    return kb.as_markup()


@dp.message(CommandStart())
async def process_start_command(msg: Message):
    await msg.answer(
        "Нажмите на кнопку подключиться",
        reply_markup=kb_web_app(),
    )


async def main():
    print("Бот запущен...")
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)


asyncio.run(main())
