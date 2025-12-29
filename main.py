import os
import telebot
from openai import OpenAI

BOT_TOKEN = os.getenv("BOT_TOKEN")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

bot = telebot.TeleBot(BOT_TOKEN)
client = OpenAI(api_key=OPENAI_API_KEY)

@bot.message_handler(commands=['start'])
def start(msg):
    bot.reply_to(
        msg,
        "🤖 Olá! Sou a BRZ LEO IA.\n\nPergunte qualquer coisa sobre programação, estudos ou tecnologia."
    )

@bot.message_handler(func=lambda m: True)
def chat(msg):
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "Você é uma IA em português que ajuda em programação."},
                {"role": "user", "content": msg.text}
            ]
        )

        bot.reply_to(msg, response.choices[0].message.content)

    except Exception as e:
        bot.reply_to(msg, "❌ Erro ao gerar resposta.")
        print(e)

print("🤖 Bot iniciado com sucesso!")
bot.infinity_polling()