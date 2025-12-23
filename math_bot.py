import telebot
import random
import os

TOKEN = os.getenv("TOKEN")
bot = telebot.TeleBot(TOKEN)

user_data = {}

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(
        message.chat.id,
        "👋 Привет!\n"
        "Я бот для улучшения знаний по математике 📚\n\n"
        "Напиши класс (5–11):"
    )

@bot.message_handler(func=lambda m: m.text.isdigit() and 5 <= int(m.text) <= 11)
def choose_class(message):
    grade = int(message.text)
    user_data[message.chat.id] = {"grade": grade, "answer": None, "score": 0}
    send_task(message.chat.id)

def send_task(chat_id):
    grade = user_data[chat_id]["grade"]

    if grade <= 6:
        a, b = random.randint(1, 20), random.randint(1, 20)
        answer = a + b
        task = f"{a} + {b} = ?"

    elif grade <= 8:
        a, b = random.randint(2, 20), random.randint(2, 10)
        answer = a * b
        task = f"{a} × {b} = ?"

    else:
        a = random.randint(2, 15)
        answer = a * a
        task = f"{a}² = ?"

    user_data[chat_id]["answer"] = answer
    bot.send_message(chat_id, f"✏️ Реши пример:\n{task}")

@bot.message_handler(func=lambda m: m.text.lstrip('-').isdigit())
def check_answer(message):
    chat_id = message.chat.id

    if chat_id not in user_data:
        bot.send_message(chat_id, "Сначала напиши класс (5–11)")
        return

    correct = user_data[chat_id]["answer"]
    user_answer = int(message.text)

    if user_answer == correct:
        user_data[chat_id]["score"] += 1
        bot.send_message(chat_id, "✅ Правильно! Молодец 👏")
    else:
        bot.send_message(chat_id, f"❌ Неправильно.\nПравильный ответ: {correct}")

    bot.send_message(chat_id, f"🏆 Твой счёт: {user_data[chat_id]['score']}")
    send_task(chat_id)

bot.infinity_polling()
