import os
import google.generativeai as genai
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# کلیلا Google AI ل ڤێرە بدانە
GOOGLE_AI_KEY = os.getenv("GOOGLE_AI_KEY")

# TOKEN'ێ بۆتی ل ڤێرە بدانە
BOT_TOKEN = os.getenv("8417112028:AAF0byz-7QsnVO0xEITs543zW_8vNwgNgvk")

# ئامادەکرنا مۆدێلێ زیرەکیا دەستکرد
genai.configure(api_key=GOOGLE_AI_KEY)
model = genai.GenerativeModel('AIzaSyACrlEbyeNgFcxlqjvr-5NZBC49CuSUI2U')
chat = model.start_chat(history=[])

# فەرمانا /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "سلاڤ! ئەز بۆتەکێ زیرەکیا دەستکرد مە.\n"
        "هەر پرسیارەکا تە هەبیت یان تە بڤێت باخڤی، ئەز یێ ئامادەمە ب بادینی بەرسڤا تە بدەم."
    )

# بەرسڤدانا پەیامان
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_input = update.message.text
    
    # گۆتنا بۆتێ زیرەک
    instruction = f"تنێ ب زاراڤێ کوردی یێ بادینی بەرسڤ بدە. هەول بدە بەرسڤێن تە کورت و تژی رامان بن. ئەڤە پەیاما بکارئینەری یە: '{user_input}'"
    
    try:
        # هنارتنا پەیامێ بۆ مۆدێلی و وەرگرتنا بەرسڤێ
        response = chat.send_message(instruction)
        
        # بەرسڤدانا بکارئینەری
        await update.message.reply_text(response.text)
    except Exception as e:
        await update.message.reply_text(f"لێببورە، هەڵەیەک چێبوو: {e}")

# کارپێکرنا بۆتی
def main():
    print("بۆت دەستپێکر...")
    
    application = Application.builder().token(BOT_TOKEN).build()

    application.add_handler(CommandHandler("start", start))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    application.run_polling()

if __name__ == '__main__':
    main()
