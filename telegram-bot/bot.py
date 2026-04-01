from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TOKEN = "PUT_TOKEN_HERE"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Bot ready 🚀\nUse /trade")

async def trade(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = """📊 SIGNAL

XAUUSD BUY
Entry: Market
SL: 10$
TP: 20$
"""
    await update.message.reply_text(msg)

app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("trade", trade))

print("Bot running...")
app.run_polling()
