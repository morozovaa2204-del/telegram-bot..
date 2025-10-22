import telebot
import requests
import os
from dotenv import load_dotenv

# Загружаем переменные из .env (если есть)
load_dotenv()

# 🔑 Ключи теперь берутся из переменных окружения
TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")
OPENAI_KEY = os.getenv("OPENAI_KEY")

# Проверяем, что ключи заданы
if not TELEGRAM_TOKEN:
    raise ValueError("❌ TELEGRAM_TOKEN не найден. Добавь его в .env или в Render Environment Variables.")
if not OPENAI_KEY:
    raise ValueError("❌ OPENAI_KEY не найден. Добавь его в .env или в Render Environment Variables.")

# Инициализация бота
bot = telebot.TeleBot(TELEGRAM_TOKEN)

# 📩 Функция для обращения к ChatGPT через API
def ask_chatgpt(message_text):
    url = "https://api.openai.com/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {OPENAI_KEY}",
        "Content-Type": "application/json"
    }
    data = {
        "model": "gpt-4o-mini",
        "messages": [
            {"role": "system", "content": "Ты дружелюбный и умный помощник."},
            {"role": "user", "content": message_text}
        ]
    }

    response = requests.post(url, headers=headers, json=data)
    response.raise_for_status()
    result = response.json()
    return result["choices"][0]["message"]["content"].strip()

# 🟢 Команда /start
@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "Привет 👋 Я твой AI-бот! Напиши мне любое сообщение — и я отвечу как ChatGPT.")

# 💬 Обработка всех сообщений
@bot.message_handler(func=lambda message: True)
def handle_message(message):
    try:
        bot.send_chat_action(message.chat.id, 'typing')
        answer = ask_chatgpt(message.text)
        bot.reply_to(message, answer)
    except Exception as e:
        bot.reply_to(message, f"⚠️ Ошибка: {e}")

# 🚀 Запуск
if __name__ == "__main__":
    print("✅
