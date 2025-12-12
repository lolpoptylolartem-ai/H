import json
import urllib.request

TOKEN = "8241679738:AAG39-jy9xbuxfhjxgb9-YLYvDPqAnQ61RE"
ADMIN = "@zxdATAKI"

def send(chat, text, kb=None):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    data = {"chat_id": chat, "text": text}
    if kb:
        data["reply_markup"] = kb
    req = urllib.request.Request(url)
    req.add_header('Content-Type', 'application/json')
    req.data = json.dumps(data).encode()
    urllib.request.urlopen(req)

def main_kb():
    return {"inline_keyboard": [[
        {"text": "📱 Telegram", "callback_data": "tg"},
        {"text": "📺 TikTok", "callback_data": "tt"}
    ],[
        {"text": "💼 Другие услуги", "callback_data": "other"}
    ]]}

def handle_callback(chat, data):
    if data == "tg":
        text = f"""✈️ НАКРУТКА ТЕЛЕГРАМ:
        
📱 Подписчики:
Боты: 100-30₽ | 500-50₽ | 1к-100₽
Русские: 100-79₽ | 1к-429₽ | 5к-1119₽
Премиум: 100-209₽ | 1к-559₽ | 3к-1200₽

👀 Просмотры:
100-30₽ | 1000-50₽ | 3000-150₽

💬 Для заказа пишите: {ADMIN}"""
    elif data == "tt":
        text = f"""📱 НАКРУТКА TIKTOK:
        
🔥 Подписчики:
100-50₽ | 500-120₽ | 1000-240₽

⚡️ Лайки:
100-30₽ | 500-90₽ | 1000-130₽

👀 Просмотры:
100-30₽ | 1000-60₽ | 3000-180₽

💬 Для заказа пишите: {ADMIN}"""
    elif data == "other":
        text = f"""💼 ДРУГИЕ УСЛУГИ:
        
🔓 Snos аккаунта - 100₽
(Tолько DC1/DC3, без премки и нфт)

📌 Сигны на заказ - 50₽/25⭐️
😎 Сайт с аккаунтами - 70₽
🚀 Папки с чатами (цена в лс)

💬 Для заказа пишите: {ADMIN}"""
    else:
        text = f"💬 Писать: {ADMIN}"
    
    send(chat, text)

offset = 0
while True:
    try:
        url = f"https://api.telegram.org/bot{TOKEN}/getUpdates?offset={offset}"
        data = json.loads(urllib.request.urlopen(url).read())
        
        for upd in data.get("result", []):
            offset = upd["update_id"] + 1
            
            if "callback_query" in upd:
                cb = upd["callback_query"]
                chat = cb["message"]["chat"]["id"]
                handle_callback(chat, cb["data"])
                
            elif "message" in upd:
                msg = upd["message"]
                if "text" in msg:
                    txt = msg["text"]
                    chat = msg["chat"]["id"]
                    
                    if "/start" in txt:
                        send(chat, "🛒 ATAKI SHOP\n\n👇 Выберите услугу:", main_kb())
                    else:
                        send(chat, f"💬 Писать: {ADMIN}")
    except:
        continue