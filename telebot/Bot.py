# import telebot
# from time import sleep

# TOKEN = "8964454816:AAFe13--TQjlViXIXeDSOJIZn-ThPqHOkF4"

# bot = telebot.TeleBot(TOKEN)

# @bot.message_handler(commands=['start'])
# def start(message):
#     bot.send_message(message.chat.id,'Привет чем я могу помочь!')

# def text(message):
#     if message.text == 'Эмне жанылык':
#         bot.send_message(message.chat.id,'пока ничего')
#     elif message.text == "что ты умеешь":
#         bot.send_message(message.chat.id, 'я умею отвечать на вопросы')
#     else:
#         bot.set_message(message.chat.id, 'Я тебя не понимаю')


# bot.infinity_polling() # запуск бота



import telebot

TOKEN = "8813386958:AAEAo2qBHcyQ8Lm_dnTqSt2Im3fGUjXz5JA"
bot = telebot.TeleBot(TOKEN)


@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id,
                     "Салам! /help командасын колдон.")


@bot.message_handler(commands=['help'])
def help_command(message):
    text = (
        "Жеткиликтүү функциялар:\n"
        "Сайт - кызыктуу сайтка шилтеме жөнөтөт.\n"
        "Фото - сүрөт жөнөтөт.\n"
        "/about - бот жөнүндө маалымат."
    )
    bot.send_message(message.chat.id, text)


@bot.message_handler(commands=['about'])
def about(message):
    bot.send_message(message.chat.id,
                     "Бул окуу үчүн түзүлгөн Telegram-бот.")


@bot.message_handler(func=lambda message: message.text.lower() == "сайт")
def site(message):
    bot.send_message(message.chat.id,
                     "https://www.wikipedia.org")


@bot.message_handler(func=lambda message: message.text.lower() == "фото")
def photo(message):
    bot.send_photo(
        message.chat.id,
        "https://picsum.photos/400"
    )


bot.infinity_polling()