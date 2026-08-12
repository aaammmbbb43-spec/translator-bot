from telegram import Update
from telegram.ext import Application, MessageHandler, ContextTypes, filters
from deep_translator import GoogleTranslator

TOKEN = "8808139107:AAFPm0Y1yEz4hzT_RSZD0vqoztW2AwxLsvc"


async def translate(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text

    try:
        result = GoogleTranslator(
            source="ru",
            target="en"
        ).translate(text)

        await update.message.reply_text(result)

    except Exception:
        await update.message.reply_text("❌ Ошибка перевода.")


app = Application.builder().token(TOKEN).build()

app.add_handler(
    MessageHandler(filters.TEXT & ~filters.COMMAND, translate)
)

print("✅ Бот запущен!")

app.run_polling()