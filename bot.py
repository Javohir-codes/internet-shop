import telebot
from telebot import types
from datetime import datetime

API_KEY = "8530857098:AAHXme3RpTGJwxnCteGc4hk48SVYkQjLAfA"
ADMIN_ID = 7665628342

bot = telebot.TeleBot(API_KEY)

price_black_pants = "150 000 сум"
price_iphone = "12 000 000 сум"
price_airforce = "700 000 сум"
price_lambo = "20 500 000 000 сум"

users = set()
pending_purchase = {}

@bot.message_handler(commands=["start"])
def start(msg):
    users.add(msg.chat.id)
    markup = types.InlineKeyboardMarkup(row_width=2)
    btn1 = types.InlineKeyboardButton("Одежда", callback_data="btn1")
    btn2 = types.InlineKeyboardButton("Техника", callback_data="btn2")
    btn3 = types.InlineKeyboardButton("Обувь", callback_data="btn3")
    btn4 = types.InlineKeyboardButton("Машина", callback_data="btn4")
    markup.add(btn1, btn2, btn3, btn4)
    bot.send_message(msg.chat.id, "Привет это интернет магазин \n Выберите что вы хотите купить", reply_markup=markup)

@bot.message_handler(commands=["admin"])
def admin(msg):
    if msg.chat.id != ADMIN_ID:
        return
    markup = types.InlineKeyboardMarkup()
    b1 = types.InlineKeyboardButton("Статистика", callback_data="stat")
    b2 = types.InlineKeyboardButton("Сообщение всем ползователям", callback_data="sendall")
    b3 = types.InlineKeyboardButton("Отправить сообщение", callback_data="senduser")
    markup.row(b1, b2, b3)
    bot.send_message(ADMIN_ID, "Админ панель", reply_markup=markup)

def send_all(msg):
    text = msg.text
    for u in users:
        bot.send_message(u, text)
    bot.send_message(ADMIN_ID, "Сообщение отправлено")

def ask_text(msg):
    uid = msg.text
    bot.send_message(ADMIN_ID, "Теперь отправь текст")
    bot.register_next_step_handler(msg, lambda m: send_user_message(uid, m.text))

def send_user_message(uid, text):
    try:
        bot.send_message(int(uid), text)
        bot.send_message(ADMIN_ID, "Отправлено")
    except:
        bot.send_message(ADMIN_ID, "Ошибка")

@bot.callback_query_handler(func=lambda call: True)
def callback(call):
    chat_id = call.message.chat.id

    if call.data == "stat" and chat_id == ADMIN_ID:
        bot.send_message(ADMIN_ID, f"Пользователей: {len(users)}")
        return

    if call.data == "sendall" and chat_id == ADMIN_ID:
        bot.send_message(ADMIN_ID, "Отправь текст Сообщение")
        bot.register_next_step_handler(call.message, send_all)
        return

    if call.data == "senduser" and chat_id == ADMIN_ID:
        bot.send_message(ADMIN_ID, "Напиши ID пользователя")
        bot.register_next_step_handler(call.message, ask_text)
        return

    if call.data == "yes":
        if chat_id in pending_purchase:
            product, price = pending_purchase.pop(chat_id)
            bot.send_message(chat_id, "Спасибо за покупку")
            bot.send_message(
                ADMIN_ID,
                f"Новый клиент,\nПользователь: {call.message.chat.username or "Нету ника"}, \nКупил: {product}\nЦена: {price}"
            )
        else:
            bot.send_message(chat_id, "Нет активной покупки")
        return

    if call.data == "no":
        if chat_id in pending_purchase:
            pending_purchase.pop(chat_id)
        start(call.message)
        return

    if call.data == "btn1":
        markup = types.InlineKeyboardMarkup()
        btn1 = types.InlineKeyboardButton("Чёрные Брюки", callback_data="product_blackpants")
        btn2 = types.InlineKeyboardButton("Назад", callback_data="Back")
        markup.add(btn1, btn2)
        bot.send_message(chat_id, "Цена: " + price_black_pants, reply_markup=markup)
        return

    if call.data == "btn2":
        markup = types.InlineKeyboardMarkup()
        btn1 = types.InlineKeyboardButton("Iphone 13 pro max", callback_data="product_iphone")
        btn2 = types.InlineKeyboardButton("Назад", callback_data="Back")
        markup.add(btn1, btn2)
        bot.send_message(chat_id, "Цена: " + price_iphone, reply_markup=markup)
        return
    if call.data == "btn3":
        markup = types.InlineKeyboardMarkup()
        btn1 = types.InlineKeyboardButton("Nike Air Force", callback_data="product_airforce")
        btn2 = types.InlineKeyboardButton("Назад", callback_data="Back")
        markup.add(btn1, btn2)
        bot.send_message(chat_id, "Цена: " + price_airforce, reply_markup=markup)
        return

    if call.data == "btn4":
        markup = types.InlineKeyboardMarkup()
        btn1 = types.InlineKeyboardButton("Lamborghini Huragan Black", callback_data="product_lambo")
        btn2 = types.InlineKeyboardButton("Назад", callback_data="Back")
        markup.add(btn1, btn2)
        bot.send_message(chat_id, "Цена: " + price_lambo, reply_markup=markup)
        return

    if call.data == "product_blackpants":
        product = "Чёрные Брюки"
        price = price_black_pants
    elif call.data == "product_iphone":
        product = "Iphone 13 pro max"
        price = price_iphone
    elif call.data == "product_airforce":
        product = "Nike Air Force"
        price = price_airforce
    elif call.data == "product_lambo":
        product = "Lamborghini Huragan Black"
        price = price_lambo
    elif call.data == "Back":
        start(call.message)
        return
    else:
        return

    pending_purchase[chat_id] = (product, price)
    markup = types.InlineKeyboardMarkup()
    btn1 = types.InlineKeyboardButton("Да", callback_data="yes")
    btn2 = types.InlineKeyboardButton("Нет", callback_data="no")
    markup.add(btn1, btn2)
    bot.send_message(chat_id, f"Вы точно хотите это купить?\n\n{product}\nЦена: {price}", reply_markup=markup)

print("Server started...")
bot.infinity_polling()