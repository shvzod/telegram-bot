from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes
import yt_dlp
import os

TOKEN = "8796033579:AAGg3rcOiomBC9tvZv75SGDJz3WSwMW_zws"

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text

    await update.message.reply_text("Processing...")

    if "http" in text:
        try:
            ydl_opts = {
                'outtmpl': 'video.%(ext)s',
                'format': 'bv*+ba/b',
                'noplaylist': True,
                'quiet': False,
                'cookiefile': 'cookies.txt'
            }


            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                import time
                time.sleep(2)
                info = ydl.extract_info(text, download=True)
                filename = ydl.prepare_filename(info)

            with open(filename, 'rb') as f:
                await update.message.reply_video(video=f)

            os.remove(filename)

        except:
            import requests

            try:
                await update.message.reply_text("Primary failed... trying backup 🔄")

                api_url = f"https://api.vevioz.com/api/button/mp4/{text}"

                await update.message.reply_text(api_url)

            except:
                await update.message.reply_text("Failed completely 😢")

    else:
        await update.message.reply_text("Send me a link!")

app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

app.run_polling()