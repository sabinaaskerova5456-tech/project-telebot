# import telebot
# from time import sleep
# from telebot.types import ReplyKeyboardMarkup , KeyboardButton

# TOKEN = "8813386958:AAEAo2qBHcyQ8Lm_dnTqSt2Im3fGUjXz5JA"

# bot = telebot.TeleBot(TOKEN)

# @bot.message_handler(commands=['start'])
# def start (message):
#     markup = ReplyKeyboardMarkup(resize_keyboard=True,row_width=2)
#     btn1 = KeyboardButton('привет')
#     btn2 = KeyboardButton ('какие новости?')
#     btn3 = KeyboardButton ('Помощь')
#     btn4 = KeyboardButton ('Любимый язык')
#     btn5 = KeyboardButton ('Python')
#     markup.add(btn1,btn2,btn3,btn4,btn5)

#     bot.send_message(message.chat.id,"Привет,{0.first_name}!\nЧем могу помочь?".format(
#         message.from_user),reply_markup=markup)
    
# @bot.message_handler(content_types=['text'])
# def text(message):
#     if message.text=="какие новости?":
#         bot.send_message(message.chat.id, 'пока ничего')
#     elif message.text == "привет" :
#         bot.send_message(message.chat.id, 'Добрый день!')
#     elif message.text =="Помощь":
#         bot.send_message(message.chat.id, 'Чем могу помочь ')
#     elif message.text == "Любимый язык":
#         bot.send_message(message.chat.id, 'Язык программирование')
#     elif message.text == "Python":
#         bot.send_message(message.chat.id, 'Python - отличный язык программирование!')

# bot.infinity_polling()

import telebot
# import os

# TOKEN = "8813386958:AAEAo2qBHcyQ8Lm_dnTqSt2Im3fGUjXz5JA"
# bot = telebot.TeleBot(TOKEN)

# # uploads папкасын түзөт
# if not os.path.exists("uploads"):
#     os.makedirs("uploads")


# @bot.message_handler(content_types=['photo'])
# def save_photo(message):
#     file_info = bot.get_file(message.photo[-1].file_id)
#     downloaded_file = bot.download_file(file_info.file_path)

#     file_name = f"uploads/photo_{message.photo[-1].file_id}.jpg"

#     with open(file_name, "wb") as new_file:
#         new_file.write(downloaded_file)

#     bot.reply_to(message, " Файл сохранен!")


# @bot.message_handler(content_types=['document'])
# def save_document(message):
#     file_info = bot.get_file(message.document.file_id)
#     downloaded_file = bot.download_file(file_info.file_path)

#     file_name = f"uploads/{message.document.file_name}"

#     with open(file_name, "wb") as new_file:
#         new_file.write(downloaded_file)

#     bot.reply_to(message, " Файл сохранен!")


# bot.infinity_polling()