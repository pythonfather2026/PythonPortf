from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    CallbackQueryHandler,
    filters
)

from storage import load_runs
from handlers import start, handle_message, button_handler

TOKEN = "8516083676:AAGMNPCkDRaxthw5uwpr2kezyJQIQFK0zMk"

load_runs()

app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(button_handler))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

app.run_polling()