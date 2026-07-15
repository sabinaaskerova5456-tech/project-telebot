# import telebot

# TOKEN = "8917398865:AAGF8mnCnKG995KetnkF9b0hf13LXhDlm9o"
# bot = telebot.TeleBot(TOKEN)

# @bot.message_handler(commands=['start'])
# def send_welcome(message):
#     keyboard = telebot.types.ReplyKeyboardMarkup(row_width=2, resize_keyboard=True)
#     button1 = telebot.types.KeyboardButton('фото')
#     button2 = telebot.types.KeyboardButton('Видео')
#     button3 = telebot.types.KeyboardButton('текст')
#     button4 = telebot.types.KeyboardButton('музыка')
#     keyboard.add(button1,button2,button3,button4)
#     bot.send_message(message.chat.id, 'Привет Чем могу помочь?'.format(message.from_user), reply_markup=keyboard)

# @bot.message_handler(func=lambda message: message.text == 'фото')
# def photo(message):
#     with open('photo_2026-07-13_13-24-47 (3).jpg', 'rb') as img:
#         bot.send_photo (message.chat.id, img)

# @bot.message_handler(func=lambda message:message.text=='Видео')
# def video(message):
#     with open('IMG_4058.mp4','rb') as video:
#         bot.send_video(message.chat.id, video)

# @bot.message_handler(func=lambda message:message.text=='текст')
# def text(message):
#     bot.send_message(message.chat.id, 'Справочноя информация')

# @bot.message_handler(func=lambda message:message.text=='музыка')
# def music(message):
#     with open('music.mp3','rb')as music:
#         bot.send_audio(message.chat.id,music)


# bot.polling() #запуск бота




