import logging
from aiogram import Bot, Dispatcher, executor
from database import init_db
import handlers
from dotenv import load_dotenv
import os

load_dotenv()
init_db()

bot = Bot(token=os.getenv("8144054046:AAHayDosWQzu3Brz3ozsvf_9fF1Bq9SLweE"))
dp = Dispatcher(bot)

# Register Handlers
dp.register_message_handler(handlers.cmd_catat, commands=['catat'])
dp.register_message_handler(handlers.cmd_lunas, commands=['lunas'])
dp.register_message_handler(handlers.cmd_download, commands=['download'])

if __name__ == '__main__':
    print("Bot Jalan...")
    executor.start_polling(dp, skip_updates=True)