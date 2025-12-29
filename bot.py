import telebot
import openai
import os

BOT_TOKEN = os.getenv("BOT_TOKEN")
OPENAI_KEY = os.getenv("OPENAI_KEY")

bot = telebot.TeleBot(BOT_TOKEN)
openai.api_key = OPENAI_KEY

SYSTEM_PROMPT = """
Você é a BRZ LEO IA 🤖, uma inteligência artificial especialista em PROGRAMAÇÃO.
Você domina TODAS as linguagens de programação, frameworks e tecnologias.
Explique de forma clara, em português, com exemplos de código bem formatados.
Ajude a corrigir erros, criar sistemas, bots, apps, APIs e cheats educacionais.
"""

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(
        message,
        "🤖 *BRZ LEO IA*\n\n"
        "Sou uma IA especialista em *todas as linguagens de programação*.\n\n"
        "Me mande qualquer dúvida, código ou ideia 💻🔥",
        parse_mode="Markdown"
    )

@bot.message_handler(func=lambda message: True)
def responder(message):
    try:
        resposta = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": message.text}
            ]
        )

        texto = resposta["choices"][0]["message"]["content"]
        bot.reply_to(message, texto)

    except Exception as e:
        bot.reply_to(message, "❌ Erro ao processar a resposta.")

print("🤖 BRZ LEO IA online...")
bot.infinity_polling()