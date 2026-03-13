import telebot
import random

bot = telebot.TeleBot('8263281836:AAGbcqTWmY8zE10chQbS-qBSaCStGfaladw')

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, "Используй /random или /dice   ")

@bot.message_handler(commands=['random', 'dice'])
def handle_game(message):
    if message.text == '/random':
        num = random.randint(1, 100)
        bot.send_message(message.chat.id, f"Ваше число {num}")
    else: 
        num = random.randint(1, 6)
        bot.send_message(message.chat.id, f"Выпало {num}")

bot.polling(none_stop=True)