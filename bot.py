import telebot

TOKEN = "8703238766:AAH6wTCugiBA-hxb6RGfsQ3hN1DNApqdn_I"
bot = telebot.TeleBot(TOKEN)

# Savollar
questions = [
    {
        "question": "Kim 'Shape of You' qo‘shig‘ini kuylagan?",
        "options": ["A) Ed Sheeran", "B) Drake", "C) Justin Bieber"],
        "answer": "A"
    },
    {
        "question": "Billie Eilish qaysi davlatdan?",
        "options": ["A) UK", "B) USA", "C) Canada"],
        "answer": "B"
    }
]

user_state = {}

@bot.message_handler(commands=['start'])
def start(message):
    user_state[message.chat.id] = 0
    send_question(message.chat.id)

def send_question(chat_id):
    q = questions[user_state[chat_id]]
    text = q["question"] + "\n" + "\n".join(q["options"])
    bot.send_message(chat_id, text)

@bot.message_handler(func=lambda message: True)
def check_answer(message):
    chat_id = message.chat.id
    idx = user_state.get(chat_id, 0)

    if idx >= len(questions):
        bot.send_message(chat_id, "Test tugadi 🎉")
        return

    correct = questions[idx]["answer"]

    if message.text.upper() == correct:
        bot.send_message(chat_id, "To‘g‘ri ✅")
    else:
        bot.send_message(chat_id, f"Noto‘g‘ri ❌ To‘g‘ri javob: {correct}")

    user_state[chat_id] += 1

    if user_state[chat_id] < len(questions):
        send_question(chat_id)
    else:
        bot.send_message(chat_id, "Test tugadi 🎉")

bot.polling()
