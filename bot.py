import asyncio
from aiogram import Bot, Dispatcher
from aiogram.types import Message

TOKEN = "8765263256:AAElamGLZqBAVyuc6WdqNfwCoZuvpKqU8fc"
OWNERS = [5428973280, 7481642174]

bot = Bot(token=TOKEN)
dp = Dispatcher()

BAD_WORDS = [
    "Продам",
    "Оренда",
    "оренда",
    "П_Р_О_Д_А_М",
    "https://",
    "Продам",
    "А_К_Ц_І_Я",
    "Послуги",
    "Пропоную послуги",
    "Акція",
    "Спам",
    "Послуги",
    "Продаю",
    "куплю",
    "Куплю",
    "продаю",
    "акція",
    "спам",
    "послуги",
    "пропоную послуги",
    "запрошення в групу",
    "продам",
    "продаж",
    "реклама",
    "Реклама",
    "ціна в лс",
    "опт",
    "Продам Дешево",
    "продам дешево",
    "Опт",
    "ОПТ",
    "Акція"
]

RULES_TEXT = (
    "🚫 Увага! Безкоштовна реклама в цій групі заборонена.\n"
    "Якщо хочеш розмістити рекламу, звертайся до адміністраторів групи.\n"
    "Лише платна реклама можлива — безкоштовна видаляється та за неї можна отримати бан.\n"
    "Дякуємо за розуміння! ✅"
)

# 🔑 Перевірка: адмін чи ні
async def is_admin(message: Message):
    member = await message.bot.get_chat_member(message.chat.id, message.from_user.id)
    return member.status in ["administrator", "creator"]

@dp.message()
async def anti_spam(message: Message):
    if not message.text:
        return

    # ✅ ІГНОРУЄМО АНОНІМНИХ АДМІНІВ (ГОЛОВНИЙ ФІКС)
    if message.sender_chat:
        return

    # ✅ ІГНОРУЄМО ВЛАСНИКІВ
    if message.from_user.id in OWNERS:
        return

    text = message.text.lower()

    if any(word.lower() in text for word in BAD_WORDS):

        # ✅ Якщо адмін — пропускаємо
        if await is_admin(message):
            return

        user = message.from_user

        # 🧹 Видалити повідомлення
        try:
            await message.delete()
        except:
            pass

        # ⚠️ Попередження
        try:
            await message.answer(RULES_TEXT)
        except:
            pass

        # 📩 Повідомлення ВСІМ власникам
        for owner_id in OWNERS:
            try:
                await bot.send_message(
                    owner_id,
                    f"🚨 СПАМ!\n\n"
                    f"👤 {user.full_name}\n"
                    f"🆔 {user.id}\n"
                    f"💬 {message.text}"
                )
            except:
                pass


async def main():
    print("🤖 Бот працює...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())