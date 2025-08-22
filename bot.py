import time, threading, schedule
from telebot import TeleBot

API_TOKEN = '<api_token>'
bot = TeleBot("8311560244:AAF1Au71mC88OUFtYKvM4WnzB6_3an71rTw")


@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "Hi! Use /set <seconds> to set a timer")

@bot.message_handler(commands=['help'])
def send_welcome(message):
    bot.reply_to(message, "Hi! Use /set <seconds> to set a timer. Use /unset to unset the timer")

def beep(chat_id) -> None:
    """Send the beep message."""
    bot.send_message(chat_id, text='Beep!')


@bot.message_handler(commands=['set'])
def set_timer(message):
    args = message.text.split()
    if len(args) > 1 and args[1].isdigit():
        sec = int(args[1])
        schedule.every(sec).seconds.do(beep, message.chat.id).tag(message.chat.id)
    else:
        bot.reply_to(message, 'Usage: /set <seconds>')


@bot.message_handler(commands=['unset'])
def unset_timer(message):
    schedule.clear(message.chat.id)


if __name__ == '__main__':
    threading.Thread(target=bot.infinity_polling, name='bot_infinity_polling', daemon=True).start()
    while True:
        schedule.run_pending()
        time.sleep(1)
