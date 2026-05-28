import telebot
from flask import Flask
import threading
import os

# შენი ტოკენი
BOT_TOKEN = "8659730244:AAExdk62OY6GCX64xmm_C3i4VsE6hOrHSzM"
bot = telebot.TeleBot(BOT_TOKEN)

# Render-ისთვის საჭირო ვებ-სერვერი
app = Flask(__name__)

@app.route('/')
def home():
    return "ბოტი მუშაობს სტაბილურად!"

business_responses = {
    "ფასი": "💰 ამ პროდუქტის ფასია 45 ლარი! მიწოდება უფასოა მთელ საქართველოში.",
    "მისამართი": "📍 ჩვენი მაღაზია მდებარეობს: პეკინის გამზირი #14, თბილისი.",
    "ნომერი": "📞 დაგვიკავშირდით ნომერზე: 599 12 34 56"
}

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "👋 გამარჯობა! კეთილი იყოს თქვენი მობრძანება ჩვენს მაღაზიაში.")

@bot.message_handler(func=lambda message: True)
def echo_all(message):
    user_text = message.text.lower()
    for key in business_responses:
        if key in user_text:
            bot.reply_to(message, business_responses[key])
            return
    bot.reply_to(message, "🤖 ოპერატორი მალე გიპასუხებთ!")

def run_bot():
    bot.polling(none_stop=True)

if __name__ == "__main__":
    # ჩავრთოთ ბოტი ცალკე ნაკადში
    threading.Thread(target=run_bot).start()
    # ჩავრთოთ ვებ-სერვერი პორტზე, რასაც Render-ი ითხოვს
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
