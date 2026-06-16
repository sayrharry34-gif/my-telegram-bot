
import os
import random
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, CommandHandler, filters, ContextTypes

TOKEN = os.environ.get("TOKEN")
ALLOWED_USER_IDS = [7394479006, 6095036635]
target_users = set()

REPLIES = [
    """စောက်ဖာသည်မလေးငါ့မာဆယ်ဘဝရှိရင်ဆယ်ဘဝလုံးထိုင်ဆဲပေးမယ် နင်ကတော့ နင့်ရဲ့ပန်းနုသွေးတဲ့ သုတ်လည်မျိုဝင်တဲ့အသံနဲ့နင့်ကိုကူမဲ့ကယ်မဲ့သူရဲ့ဘောကိုပြေးဆွဲလာခဲ့ငါကတော့သမင်ခွေထိုင်သလိုထိုင်ပြီးနင်တို့အလာလမ်းမာနင့်‌အမေစောက်ပက်ကို မန်းမှုတ်ပြီးတွင်းအဖြစ်ပြောင်းလဲထားမယ် နင်ဘောဆွဲတဲ့သူကောနင်ကောနင်တို့အမေစောက်ပက်ဘယ်လောက်နံကြောင်းဆိုဒ်အကြီးချဲ့ထားတဲ့ငါ့ရဲ့ကျေးဇူးကြောင့်အဝတစ်ပြဲသာရှူပေတော့ စောက်ဖာသည်မလေး မချိမငင်လာမလုပ်နဲ့ငါကနင့်ကိုပဲဆဲမာမဟုတ်ဘူးဟိုဖာသည်မတွေ ကိုကောဟိုစောက်ဖာသည်မသားတွေ‌ကိုကောတစ်လှည့်ဆီပတ်ဆဲပေးဦးမာ ငါလိုးမဝက်တွေ နားအပူမခံနိုင်ရင် ပြေးသာပြေးထားနင်တို့အဆီတွေကိုဘယ်သူမှမသည်ပေးဘူးပြေးသာပြေးထားငါလိုက်လို့မှီရင်တော့ဝိတ်ကျသွားအောင်ကိုလီးနဲ့ပစ်ထိုးပေးဦးမာ""",
    
    """စောက်ဖာသည်မလေးနင့်စောက်ပက်ထဲလေခိုနေတာလား ကြပ်ကြပ်သတိထား နင့်အမေလင်များနေတာလားငါ့ကို နင်ဘောမတဲ့လူကအစနင့်အိမ်ကစောက်ဉာဏ်ပိန်းပိန်းနဲ့မင်းမိဘတွေအထိပါပါခိုင်းတယ် အကုန်လီးနဲ့ထုချပေးမယ် ဆုံးသွားတဲ့နင့်အဖေတွေပါအောက်လမ်းနဲ့ပြန်ခေါ်လိုက် လီးနဲ့စောက်ခွက်တစ်ယောက်ချင်းရိုက်ပေးမယ် ငါအခုလိုဆဲလို့လဲဘုရားတမနေနဲ့နင်တမယ့်ဘုရားကနင့်ကိုကောင်း‌ကင်ကနေ လှောင်ရီပြီး နင့်ခွေးခေါင်းကိုတောင်လီးနဲ့ထုချသွားဦးမယ်စောက်ဖာသည်မလေး ငါမှန်ရာပြောရင်နင့်စောက်ဖုတ်ဝဲဆွဲပါစေ လောက်တက်ပါစေ စောက်ပန်းနုသွေးမှမသိမသာလိုက်ဖားပြီးရန်လိုက်တိုက်တဲ့စောက်မြွေခွေးအစုတ်ပလုတ်မ နင်ကိုယ်တိုင်သာအဆဲခံပေတော့ ဖာသည်မလေး နင်ကပ်တဲ့ဘောတွေလောက်ကတော့ လက်သန်းနဲ့တောင်တောက်ချရတယ် နင်မနိပူလိပ်နေကြဖာသည်မသားလို့ထင်‌ေနတာလားနင်တို့ထက်လည်လို့ telegram, msgr , discord, Instagram မာပတ်ဆဲလာတာ နင်တို့လောက်ကလီးတစ်ချက်ရမ်းတာနဲ့တင်ငါးပါးမှောက်ကုန်မယ်""",
    
    """မင်းရဲ့ အော်ဟစ်သံကပင်လယ်ပြင်ကလှိုင်းတံပိုးတွေလိုဆူညံနေပေမဲ့ Poseidon ရဲ့ သုံးခွလှံရှေ့မှာ အရာအားလုံး ငြိမ်သက်သွားရသလိုပဲ ငါ့ရဲ့ တည်ငြိမ်မှုနဲ့ အဆင့်အတန်းက မင်းရဲ့ ဒေါသတွေကို အချိန်မရွေး လွှမ်းမိုးထိန်းချုပ်ထားလို့ရတယ် စောက်ဖာသည်မလေး၊ နင်ကပ်တဲ့ဘောတွေလောက်ကတော့ လက်သန်းနဲ့တောင်တောက်ချရတယ်""",
    
    """နင်တို့လောက်ကလီးတစ်ချက်ရမ်းတာနဲ့တင်ငါးပါးမှောက်ကုန်မယ်။ နင်ကိုယ်တိုင်သာအဆဲခံပေတော့ ဖာသည်မလေး၊ ငါမှန်ရာပြောရင်နင့်စောက်ဖုတ်ဝဲဆွဲပါစေ လောက်တက်ပါစေ စောက်ပန်းနုသွေးမှမသိမသာလိုက်ဖားပြီးရန်လိုက်တိုက်တဲ့စောက်မြွေခွေးအစုတ်ပလုတ်မ။""",
    
    """ဒီလောက်နဲ့ပဲ ရပ်လိုက်တော့။ မင်းရဲ့ အောက်ခြေကရုန်းကန်မှုတွေကို ငါကြည့်ရတာ ပျင်းဖို့ကောင်းနေပြီ။ နင်တို့အဆီတွေကိုဘယ်သူမှမသည်ပေးဘူးပြေးသာပြေးထား ငါလိုက်လို့မှီရင်တော့ဝိတ်ကျသွားအောင်ကိုလီးနဲ့ပစ်ထိုးပေးဦးမာ။""",
    
    """မင်းရဲ့ အော်ဟစ်သံကပင်လယ်ပြင်ကလှိုင်းတံပိုးတွေလိုဆူညံနေပေမဲ့ Poseidon ရဲ့ သုံးခွလှံရှေ့မှာ အရာအားလုံး ငြိမ်သက်သွားရသလိုပဲ ငါ့ရဲ့ တည်ငြိမ်မှုနဲ့ အဆင့်အတန်းက မင်းရဲ့ ဒေါသတွေကို အချိန်မရွေး လွှမ်းမိုးထိန်းချုပ်ထားလို့ရတယ်""",
    
    """စောက်အိမ်ဖော်မနင့် location ကိုသာငါမရစေနဲ့ရလို့ကတော့နင့်ခေါင်းလာတက်ဖြုတ်ပေးမယ် လူကြည့်တော့အိမ်ဖော်အဆင့်တန်းနဲ့ဆဲတာတောင်သေချာမဆဲနိုင်ရှာဘူး copy paste တာတောင်ခွေးအကြီးလှည်းနင်းသလိုဖြစ်နေတာ နင်က ငါ့ကိုစဆဲကတည်းကတကယ့်နွံထဲနစ်နေတဲ့ဝက်ကြီးနဲ့တူတယ် နင်ရုန်းလေနစ်လေပဲတုတ်တုတ်မလှုပ်နဲ့စောက်ဖာသည်မလေး""",
    
    """ကမ္ဘာကြီးကို ထမ်းထားရရုံနဲ့ ကမ္ဘာကြီးကို အစိုးရတာလို့ထင်‌ေနတာလားမင်း ထမ်းပိုးထားရတဲ့ ကမ္ဘာမြေနဲ့ ပင်လယ်ပြင်ကို အချိန်မရွေး ဖျက်ဆီးပစ်နိုင်တဲ့ မိုးကြိုးစက်အာဏာက ငါ့လက်ထဲမှာပဲ မင်းရဲ့ ဖြစ်တည်မှုက ငါ့ရဲ့ ကရုဏာအပေါ်မှာပဲ တည်မှီတယ်"""
]

def is_owner(update: Update):
    return update.effective_user.id in ALLOWED_USER_IDS

async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🤖 **Bot Ready.**\n\n✅ /add [username] - Target ထည့်ရန်\n✅ /sae - Target အားလုံးကိုဆဲရန်")

async def add_target(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not is_owner(update): return
    if context.args:
        username = context.args[0].replace('@', '')
        target_users.add(username)
        await update.message.reply_text(f"✅ @{username} ကို target ထည့်လိုက်ပြီ။")
    else:
        await update.message.reply_text("❌ အသုံးပြုပုံ - /add username")

async def sae_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not is_owner(update): return
    if not target_users:
        await update.message.reply_text("❌ Target မရှိပါ။")
        return
    for user in target_users:
        await update.message.reply_text(f"@{user} " + random.choice(REPLIES))

async def auto_reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message.chat.type in ['group', 'supergroup']:
        username = update.message.from_user.username
        if username and username in target_users:
            await update.message.reply_text(random.choice(REPLIES))

if __name__ == '__main__':
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start_command))
    app.add_handler(CommandHandler("add", add_target))
    app.add_handler(CommandHandler("sae", sae_command))
    app.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), auto_reply))
    print("✅ Bot running...")
    app.run_polling()
