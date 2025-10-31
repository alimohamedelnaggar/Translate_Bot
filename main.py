import os
import pytesseract
from PIL import Image
from deep_translator import GoogleTranslator
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# إعداد المترجم (اللغة المستهدفة = العربية)
translator = GoogleTranslator(source='auto', target='ar')

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("👋 أهلاً! أرسل لي نص أو صورة وسأترجمها لك 🔤🖼️")

async def translate_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    translated = translator.translate(text)
    await update.message.reply_text(f"🌍 الترجمة:\n{translated}")

async def translate_image(update: Update, context: ContextTypes.DEFAULT_TYPE):
    photo = update.message.photo[-1]
    file = await photo.get_file()
    file_path = "image.jpg"
    await file.download_to_drive(file_path)

    # قراءة النص من الصورة
    text = pytesseract.image_to_string(Image.open(file_path))
    if not text.strip():
        await update.message.reply_text("😕 لم أستطع العثور على نص داخل الصورة.")
        return

    translated = translator.translate(text)
    await update.message.reply_text(f"📝 النص المستخرج:\n{text}\n\n🌍 الترجمة:\n{translated}")

def main():
    TOKEN = os.getenv("8171513919:AAGVBhIv3ML3XHYzHw6QPa9Werzv6GNAVH0")
    if not TOKEN:
        print("⚠️ خطأ: لم يتم العثور على BOT_TOKEN في متغيرات البيئة.")
        return

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, translate_text))
    app.add_handler(MessageHandler(filters.PHOTO, translate_image))

    print("✅ البوت يعمل الآن...")
    app.run_polling()

if __name__ == "__main__":
    main()
