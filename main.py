from telegram import Update
from telegram.ext import Application, MessageHandler, filters, ContextTypes


TOKEN = "8443725643:AAFgF-M2BLKFkqwPaPyGBqANAbYbwWhODYI"


async def get_group_id(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat = update.effective_chat
    if chat:
        chat_id = chat.id
        await update.effective_message.reply_text(f"Guruh yoki kanal ID: {chat_id}")
    else:
        await update.effective_message.reply_text("Chat topilmadi ❌")

def main():
    app = Application.builder().token(TOKEN).build()

  
    app.add_handler(MessageHandler(filters.ALL, get_group_id))

    print("Bot ishga tushdi...")
    app.run_polling()

if __name__ == "__main__":
    main()
