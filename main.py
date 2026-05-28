import os
from fastapi import FastAPI, Request
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters

# إنشاء FastAPI
app = FastAPI()

# التوكن
TOKEN = "8939655925:AAE4rbks36TroZn58RXZUDN7wT07LwlzLNU"

# رابط Render
RENDER_EXTERNAL_URL = os.getenv("RENDER_EXTERNAL_URL")

# إنشاء تطبيق التلجرام
tg_app = Application.builder().token(TOKEN).build()


# أمر /start
async def start(update: Update, context):
    await update.message.reply_text(
        "أهلاً بك 👋 البوت يعمل الآن بنظام Webhook!"
    )


# الرد على الرسائل
async def handle_message(update: Update, context):

    text = (update.message.text or "").lower()

    if "كيف حالك" in text:
        await update.message.reply_text(
            "😊 بخير شكراً لسؤالك"
        )

    elif "مرحبا" in text or "اهلا" in text or "السلام" in text:
        await update.message.reply_text(
            "👋 أهلاً وسهلاً"
        )

    elif "مين انت" in text or "من انت" in text:
        await update.message.reply_text(
            "🤖 أنا بوت بسيط"
        )

    elif "شكرا" in text or "thanks" in text:
        await update.message.reply_text(
            "🌸 العفو"
        )

    elif "باي" in text or "سلام" in text:
        await update.message.reply_text(
            "👋 مع السلامة"
        )

    else:
        await update.message.reply_text(
            f"لقد قلت: {update.message.text}"
        )


# إضافة المعالجات
tg_app.add_handler(CommandHandler("start", start))
tg_app.add_handler(
    MessageHandler(filters.TEXT & (~filters.COMMAND), handle_message)
)


# عند تشغيل السيرفر
@app.on_event("startup")
async def on_startup():

    await tg_app.initialize()

    webhook_url = f"{RENDER_EXTERNAL_URL}/webhook"

    await tg_app.bot.set_webhook(url=webhook_url)

    print(f"Webhook set to: {webhook_url}")


# استقبال الرسائل
@app.post("/webhook")
async def process_update(request: Request):

    data = await request.json()

    update = Update.de_json(data, tg_app.bot)

    await tg_app.process_update(update)

    return {"status": "ok"}


# الصفحة الرئيسية
@app.get("/")
def home():
    return {
        "message": "البوت يعمل بنجاح"
    }
