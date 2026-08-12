import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

# Logging (Xatoliklarni terminalda ko'rib turish uchun)
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)

# -------------------------------------------------------------
# 1. SOZLAMALAR VA SOZLAMALARINGIZ
# -------------------------------------------------------------
BOT_TOKEN = "8952351290:AAEBZ6UBmzUkzXa1BsKDijgGXYJST-ckDX0"
ADMIN_USERNAME = "CODEX_3Dprinter"
CHANNEL_LINK = "https://t.me/CODEX_Market_shop"

# -------------------------------------------------------------
# 2. MAHSULOTLAR BAZASI
# (Kanalga qo'shgan yangi mahsulotingiz va rasmi linkini shu yerga to'ldirasiz)
# -------------------------------------------------------------
PRODUCTS = {
    "101": {
        "name": "Nike Krossovka",
        "price": "350,000 so'm",
        "photo": "https://t.me/CODEX_Market_shop/7",  # Kanalingizdagi post havolasi
        "desc": "Klassik qulay poyabzal, barcha o'lchamlar bor.",
    },
    "102": {
        "name": "Futbolka CODEX",
        "price": "120,000 so'm",
        "photo": "https://picsum.photos/400/301",
        "desc": "100% paxta, premium sifat.",
    },
}


# -------------------------------------------------------------
# 3. BUYRUQLAR (COMMAND HANDLERS)
# -------------------------------------------------------------

# /start buyrug'i
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_name = update.effective_user.first_name

    welcome_text = (
        f"🌟 **Assalomu alaykum, {user_name}!**\n\n"
        f"✨ **CODEX Market** rasmiy botiga xush kelibsiz!\n\n"
        f"🛍 Bu yerda siz sifatli va premium mahsulotlarni qulay narxlarda xarid qilishingiz mumkin.\n\n"
        f"📌 **Sotib olish uchun:**\n"
        f"Kanaldagi mahsulot kodini botga yuboring (Masalan: `101`).\n\n"
        f"📢 **Rasmiy kanalimiz:** [CODEX Market]({CHANNEL_LINK})\n\n"
        f"Omadli xaridlar tilaymiz! 😊"
    )

    await update.message.reply_text(
        text=welcome_text, parse_mode="Markdown", disable_web_page_preview=True
    )


# /contact buyrug'i
async def contact(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [
            InlineKeyboardButton(
                "💬 Adminga yozish", url=f"https://t.me/{ADMIN_USERNAME}"
            )
        ]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)

    text = (
        "📞 **Aloqa bo'limi**\n\n"
        "Savollaringiz, takliflaringiz yoki buyurtmalar bo'yicha "
        "quyidagi tugmani bosib, bevosita adminga bog'lanishingiz mumkin:"
    )

    await update.message.reply_text(
        text=text, parse_mode="Markdown", reply_markup=reply_markup
    )


# /search buyrug'i
async def search(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [
            InlineKeyboardButton(
                "📢 Kanalga o'tish va mahsulotlarni ko'rish", url=CHANNEL_LINK
            )
        ]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)

    text = (
        "🔍 **Mahsulotlarni qidirish**\n\n"
        "Barcha yangi va mavjud mahsulotlarimiz, ularning rasmlari hamda maxsus kodlari "
        "rasmiy kanalimizda joylashtirilgan!\n\n"
        "👇 Quyidagi tugmani bosib kanalimizga o'ting, u yerdan o'zingizga yoqqan mahsulot "
        "kodini (masalan: `101`) nusxalab, shu botga yuboring:"
    )

    await update.message.reply_text(
        text=text, parse_mode="Markdown", reply_markup=reply_markup
    )


# -------------------------------------------------------------
# 4. KOD BO'YICHA MAHSULOTNI TOPISH VA CHIQARISH
# -------------------------------------------------------------
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_text = update.message.text.strip()

    # Agar foydalanuvchi yuborgan matn PRODUCTS ro'yxatida bo'lsa
    if user_text in PRODUCTS:
        product = PRODUCTS[user_text]

        caption = (
            f"📦 **{product['name']}**\n\n"
            f"💰 **Narxi:** {product['price']}\n"
            f"📝 **Tavsif:** {product['desc']}\n\n"
            f"🔢 **Mahsulot kodi:** `{user_text}`"
        )

        keyboard = [
            [
                InlineKeyboardButton(
                    "📥 Buyurtma berish (Adminga yozish)",
                    url=f"https://t.me/{ADMIN_USERNAME}",
                )
            ]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)

        # Mahsulot rasmini va ostidagi ma'lumotni yuborish
        await update.message.reply_photo(
            photo=product["photo"],
            caption=caption,
            parse_mode="Markdown",
            reply_markup=reply_markup,
        )
    else:
        # Agar kod topilmasa
        await update.message.reply_text(
            "❌ Kechirasiz, bunday kodli mahsulot topilmadi.\n"
            "Iltimos, kodni to'g'ri kiritganingizni tekshiring yoki /search tugmasi orqali kanalga o'ting."
        )


# -------------------------------------------------------------
# 5. BOTNI ISHGA TUSHIRISH
# -------------------------------------------------------------
def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()

    # Buyruqlarni ro'yxatdan o'tkazish
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("contact", contact))
    app.add_handler(CommandHandler("search", search))

    # Matnli xabarlarni tutib olish handler'i
    app.add_handler(
        MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message)
    )

    print(" Bot muvaffaqiyatli ishga tushdi...")
    app.run_polling()


if __name__ == "__main__":
    main()