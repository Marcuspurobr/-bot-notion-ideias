from telegram.ext import Application, CommandHandler
from telegram import Update
from dotenv import load_dotenv
from tools.notion import adicionar_card
import os

async def adicionar_ideia(update, context):
    try:
        ideia = " ".join(context.args[0:])
        adicionar_card(ideia)
        await update.message.reply_text(f"Ideia '{ideia}' adicionada no Notion!")

    except IndexError:
        await update.message.reply_text("Use: /ideia nome da ideia")


load_dotenv()

app = Application.builder().token(os.getenv("TOKEN")).build()
app.add_handler(CommandHandler(["ideia"], adicionar_ideia))
app.run_polling(allowed_updates=Update.ALL_TYPES)