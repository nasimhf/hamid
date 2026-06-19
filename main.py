# ===================== بوت تليجرام للهواتف =====================
import requests
import time
import json
from datetime import datetime

# ===================== توكن البوت =====================
BOT_TOKEN = "8330182703:AAF_Li7LP-6z8jSkVDOVq-fVKa4t2eU3euE"

# ===================== دوال Telegram API =====================
def send_message(chat_id, text):
    """إرسال رسالة"""
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    data = {
        "chat_id": chat_id,
        "text": text,
        "parse_mode": "HTML"
    }
    try:
        response = requests.post(url, data=data, timeout=10)
        return response.json()
    except Exception as e:
        print(f"خطأ في الإرسال: {e}")
        return None

def get_updates(offset=None):
    """جلب التحديثات"""
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/getUpdates"
    params = {"timeout": 30}
    if offset:
        params["offset"] = offset
    try:
        response = requests.get(url, params=params, timeout=35)
        return response.json().get("result", [])
    except Exception as e:
        print(f"خطأ في الجلب: {e}")
        return []

def handle_message(message):
    """معالجة الرسائل"""
    chat_id = message["chat"]["id"]
    
    if "text" in message:
        text = message["text"]
        
        if text == "/start":
            send_message(chat_id, """
🌟 <b>مرحباً بك في البوت!</b>

📌 <b>الأوامر المتاحة:</b>
• /start - عرض هذه الرسالة
• /help - المساعدة
• /status - حالة البوت
• /time - الوقت الحالي

📤 أرسل أي شيء وسأرد عليك!
""")
        elif text == "/help":
            send_message(chat_id, """
📖 <b>المساعدة</b>

🔹 /start - القائمة الرئيسية
🔹 /help - هذه الرسالة
🔹 /status - حالة البوت
🔹 /time - الوقت الحالي

💡 أرسل أي نص وسأعكسه لك!
""")
        elif text == "/status":
            send_message(chat_id, """
✅ <b>حالة البوت</b>

📊 الحالة: يعمل ✅
📡 المنصة: هاتف (Pydroid)
🐍 الإصدار: Python 3.x
""")
        elif text == "/time":
            now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            send_message(chat_id, f"🕐 <b>الوقت الحالي:</b>\n<code>{now}</code>")
        else:
            # عكس النص
            reversed_text = text[::-1]
            send_message(chat_id, f"📩 <b>استلمت:</b> {text}\n\n🔄 <b>معكوس:</b> {reversed_text}")

# ===================== التشغيل الرئيسي =====================
def main():
    print("=" * 40)
    print("🤖 بوت تليجرام يعمل على الهاتف!")
    print("✅ البوت يعمل...")
    print("📡 جاري الاستماع للرسائل...")
    print("=" * 40)
    
    last_update_id = 0
    
    while True:
        try:
            updates = get_updates(last_update_id + 1)
            
            for update in updates:
                last_update_id = update["update_id"]
                
                if "message" in update:
                    handle_message(update["message"])
            
            time.sleep(1)
            
        except Exception as e:
            print(f"❌ خطأ: {e}")
            time.sleep(5)

if __name__ == "__main__":
    main()