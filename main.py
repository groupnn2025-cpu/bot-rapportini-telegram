
import os
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👷‍♂️ Benvenuto nel bot Rapportini!\n\n"
        "Il bot è attivo correttamente.\n"
        "Scrivi /rapportino per iniziare."
    )

async def rapportino(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📋 Funzione rapportino attiva (MVP)."
    )

def main():
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("rapportino", rapportino))
    app.run_polling()

if __name__ == "__main__":
    main()
