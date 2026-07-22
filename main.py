import os
import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.types import (
    Message,
    CallbackQuery,
    InlineKeyboardMarkup,
    InlineKeyboardButton,
)

BOT_TOKEN = os.getenv("BOT_TOKEN")
CHANNEL = "@jahonov_1"

bot = Bot(BOT_TOKEN)
dp = Dispatcher()


def keyboard():
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="📢 Kanalga obuna bo'lish",
                    url="https://t.me/jahonov_1",
                )
            ],
            [
                InlineKeyboardButton(
                    text="✅ Tekshirish",
                    callback_data="check_sub",
                )
            ],
        ]
    )


async def subscribed(user_id):
    member = await bot.get_chat_member(CHANNEL, user_id)
    return member.status in ("member", "administrator", "creator")@dp.message(CommandStart())
async def start(message: Message):
    if await subscribed(message.from_user.id):
        await message.answer(
            "✅ Xush kelibsiz! Endi botdan foydalanishingiz mumkin."
        )
    else:
        await message.answer(
            "❗ Botdan foydalanish uchun avval kanalga obuna bo'ling.",
            reply_markup=keyboard(),
        )


@dp.callback_query(F.data == "check_sub")
async def check(callback: CallbackQuery):
    if await subscribed(callback.from_user.id):
        await callback.message.edit_text(
            "✅ Rahmat! Endi botdan foydalanishingiz mumkin."
        )
    else:
        await callback.answer(
            "❌ Siz hali kanalga obuna bo'lmagansiz!",
            show_alert=True,
        )


async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
