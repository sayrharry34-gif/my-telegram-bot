import os
import random
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, CommandHandler, filters, ContextTypes

TOKEN = os.environ.get("TOKEN")
target_users = set()

# စာသားများ (အပေါ်ကအတိုင်း)
REPLIES = [ "စာသား(၁)", "စာသား(၂)", "စာသား(၃)" ]

# Target Add လုပ်ခြင်း (ဘယ်နေရာမှာမဆို ရိုက်လို့ရတယ်)
async def add_target(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if context.args:
        username = context.args[0].replace('@', '')
        target_users.add(username)
        await update.message.reply_text(f"✅ @{username} ကို target စာရင်းထဲ ထည့်လိုက်ပြီ။")
    else:
        await update.message.reply_text("အသုံးပြုပုံ - /add username")

# Auto Reply (Group ထဲမှာပဲ အလုပ်လုပ်စေချင်ရင်)
async def auto_reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # Group ထဲက စာသာလျှင်၊ ပြီးတော့ Target List ထဲမှာရှိရင်
    if update.message.chat.type in ['group', 'supergroup']:
        username = update.message.from_user.username
        if username and username in target_users:
            await update.message.reply_text(random.choice(REPLIES))

if __name__ == '__main__':
    app = ApplicationBuilder().token(TOKEN).build()
    
    app.add_handler(CommandHandler("add", add_target))
    app.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), auto_reply))
    
    print("✅ Bot စတင်အလုပ်လုပ်နေပါပြီ...")
    app.run_polling()
