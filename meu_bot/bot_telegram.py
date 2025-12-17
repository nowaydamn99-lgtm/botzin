from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, ChatMemberHandler
from database import get_connection, init_db
from config import BOT_TOKEN
from datetime import datetime
import asyncio


init_db()


async def registrar_grupo(update: Update, context: ContextTypes.DEFAULT_TYPE):
chat = update.my_chat_member.chat
novo_status = update.my_chat_member.new_chat_member.status


conn = get_connection()
cur = conn.cursor()


if novo_status in ["member", "administrator"]:
cur.execute(
"INSERT OR IGNORE INTO grupos (telegram_id, nome, data_entrada, ativo) VALUES (?, ?, ?, 1)",
(chat.id, chat.title, datetime.now().isoformat())
)
else:
cur.execute("UPDATE grupos SET ativo = 0 WHERE telegram_id = ?", (chat.id,))


conn.commit()
conn.close()


async def main():
app = ApplicationBuilder().token(BOT_TOKEN).build()
app.add_handler(ChatMemberHandler(registrar_grupo, ChatMemberHandler.MY_CHAT_MEMBER))
await app.run_polling()


if __name__ == "__main__":
asyncio.run(main())