import os
from telebot import types, TeleBot
from dotenv import load_dotenv


# Load environment variables from .env file
load_dotenv()
TOKEN = os.getenv("BOT_TOKEN")

if not TOKEN:
    raise ValueError("No TOKEN found in environment variables. Make sure .env file is set correctly.")

# Create the bot instance
bot = TeleBot(TOKEN)

# -------------------------------
# Keyboard builder
# -------------------------------
def main_menu():
    """Create and return an inline keyboard with 3 buttons."""
    markup = types.InlineKeyboardMarkup(row_width=2)
    
    # Button: About us
    btn_about = types.InlineKeyboardButton(
        "📘 درباره ما",
        callback_data="about"
    )
    # Button: Support
    btn_support = types.InlineKeyboardButton(
        "🎧 پشتیبانی",
        callback_data="support"
    )
    # Button: Pricing
    btn_price = types.InlineKeyboardButton(
        "💰 قیمت",
        callback_data="pricing"
    )
    
    # Add buttons to keyboard. row_width=2 will put first two in one row,
    # and the third one automatically in a new row
    markup.add(btn_about, btn_support, btn_price)
    return markup

# -------------------------------
# Command handler for /start
# -------------------------------
@bot.message_handler(commands=['start'])
def send_welcome(message):
    """Send a welcome message with the main inline keyboard."""
    welcome_text = (
        "Hello! What do you want? 👀"
    )
    bot.send_message(
        message.chat.id,
        welcome_text,
        reply_markup=main_menu()
    )
    

# -------------------------------
# Callback query handler for inline buttons
# -------------------------------
@bot.callback_query_handler(func=lambda call: True)
def handle_query(call):
    """Process all inline button clicks."""
    # Show a small notification (popup) to the user
    if call.data == "about":
        bot.answer_callback_query(call.id, "Learn more about us.")
        bot.send_message(
            call.message.chat.id, "We are a small team passionate about\
            building useful Telegram bots."
        )
        
    elif call.data == "support":
        bot.answer_callback_query(call.id, "Support request registered.")
        bot.send_message(
            call.message.chat.id,
            "Please describe your issue here. Our team will get back to you soon. 🐸"
        )
    
    elif call.data == "pricing":
        bot.answer_callback_query(call.id, "Viewing price list.✨")
        bot.send_message(
            call.message.cha.id, 
            "Custom bot development starts at $50.\n"
            "Monthly maintenance packages available from $20."
        )
        
    else:
        bot.answer_callback_query(call.id, "Unknown action.")
        
# -------------------------------
# Start polling
# -------------------------------
if __name__ == "__main__":
    print("Bot is running...")
    bot.infinity_polling()