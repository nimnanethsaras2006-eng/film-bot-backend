import os
from telebot import TeleBot

# BotFather ගෙන් ලැබුණු API Token එක මෙතනට දාන්න
BOT_TOKEN = '8719483458:AAF0UpoZ4TaxxRJouonQmGyg3Z43ZA53Fn8'
# ඔයාගේ User ID එක මෙතනට දාන්න
ADMIN_ID = '1761592009'

bot = TeleBot(BOT_TOKEN)

@bot.message_handler(content_types=['web_app_data'])
def handle_web_app_data(message):
    # Mini App එකෙන් එවන දත්ත ලබා ගැනීම
    received_data = message.web_app_data.data
    
    # ඇඩ්මින්ට (ඔයාට) මැසේජ් එක යැවීම
    bot.send_message(ADMIN_ID, f"🔔 **New Film Request!**\n\n{received_data}")
    
    # යූසර්ට Reply එකක් යැවීම
    bot.reply_to(message, "✅ ඔයාගේ Request එක ලැබුණා! අපි ඉක්මනින්ම ඒක එවන්නම්.")

print("Bot is running...")
bot.infinity_polling()
