import telebot
from telebot.types import ReplyKeyboardMarkup, KeyboardButton

TOKEN = "8517718241:AAGUP4QiHoaFoCmMlHpmF7Q36l-KGzPT1FA"

bot = telebot.TeleBot(TOKEN)

def get_main_menu():
    markup = ReplyKeyboardMarkup(
        resize_keyboard=True,
        row_width=2
    )

    markup.add(KeyboardButton("Ишга қабул қилиш 👨‍💼"))
    markup.add(KeyboardButton("Махсулотларимиз ҳақида маълумот 🛒"))
    markup.add(KeyboardButton("Завод локацияси 📍"))
    markup.add(KeyboardButton("Завод локацияси 2 📍"))
    

    return markup


@bot.message_handler(commands=['start'])
def start(message):
    welcome_text = (
        "Ассалому алайкум!\n\n"
        "Қуйидаги тугмалардан бирини танланг 👇"
    )

    bot.send_message(
        message.chat.id,
        welcome_text,
        reply_markup=get_main_menu()
    )


@bot.message_handler(func=lambda message: True)
def handle_menu(message):
    text = message.text.lower()

    if "ишга қабул" in text or "ishga qabul" in text:
        bot.reply_to(
            message,
            "Ишга қабул қилиш бўйича маълумот:\n\n"
            "Резюме юборинг ёки қўнғироқ қилинг:\n\n"
            "+998 93 380 03 18\n"
            "+998 98 368 07 40\n"
            "+998 93 380 03 46"
        )

    elif "махсулотларимиз" in text or "mahsulotlarimiz" in text:
        bot.reply_to(
            message,
            "Махсулотларимиз ҳақида маълумот олиш учун қўнғироқ қилинг:\n\n"
            "+998 90 973-19-12\n"
            "+998 93 515-55-85\n"
            "+998 95 505-19-12\n"
            "+998 95 505-19-13"
        )


    elif "завод локацияси" in text or "zavod" in text or "lokatsiya" in text:
        zavod_lat = 41.245100
        zavod_lon = 69.351548

        bot.send_location(
            message.chat.id,
            latitude=zavod_lat,
            longitude=zavod_lon
        )

        bot.send_message(
            message.chat.id,
            "Заводимиз шу жойда жойлашган 📍"
        )
        
    elif "офис локацияси" in text or "ofis" in text or "lokatsiya" in text:
    
        ofis_lat = 40.992294
        ofis_lon = 69.372780

        bot.send_location(
            message.chat.id,
            latitude=ofis_lat,
            longitude=ofis_lon
        )

        bot.send_message(
            message.chat.id,
            "Заводимиз шу жойда жойлашган 📍"
        )

    else:
        bot.reply_to(
            message,
            "Илтимос, менюдан тугма танланг ёки /start деб ёзинг."
        )


@bot.message_handler(content_types=['contact'])
def handle_contact(message):
    contact = message.contact

    text = (
        f"Рақам қабул қилинди!\n"
        f"Исми: {contact.first_name or '—'}\n"
        f"Телефон: {contact.phone_number}"
    )

    bot.reply_to(message, text)

    bot.send_message(
        message.chat.id,
        "Раҳмат! Сиз билан тез орада боғланамиз.",
        reply_markup=get_main_menu()
    )

import time  # ← обязательно добавь эту строку в начало файла, если её нет!

# ... весь твой код выше ...

print("Бот ишга туширildi...")

# Вместо while True + polling(none_stop=True)
bot.infinity_polling(
    timeout=120,               # основной таймаут getUpdates — увеличь до 60–120 сек
    long_polling_timeout=180, # сколько Telegram держит соединение открытым
    interval=0,               # без задержки между запросами
    none_stop=True,
    allowed_updates=None      # все типы обновлений
)
