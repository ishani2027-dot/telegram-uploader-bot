import telebot


TOKEN = "8167705643:AAHOuJekHbSobdaKrXCEP5jx4s3BQFgX0_U"

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "سلام! ربات آپلودر آماده‌ست ✅")

bot.polling()
