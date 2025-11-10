import requests

def get_chat_id(token):
    print("🔍 Chat ID aranıyor...")
    
    # Önce botun bilgilerini kontrol et
    bot_info_url = f"https://api.telegram.org/bot{token}/getMe"
    bot_response = requests.get(bot_info_url)
    
    if not bot_response.json().get('ok'):
        print("❌ Token hatalı! Lütfen tokeni kontrol et.")
        return None
    
    bot_name = bot_response.json()['result']['username']
    print(f"✅ Bot bulundu: @{bot_name}")
    
    # Mesajları kontrol et
    updates_url = f"https://api.telegram.org/bot{token}/getUpdates"
    updates_response = requests.get(updates_url)
    updates_data = updates_response.json()
    
    if updates_data["ok"] and updates_data["result"]:
        chat_id = updates_data["result"][-1]["message"]["chat"]["id"]
        first_name = updates_data["result"][-1]["message"]["chat"].get("first_name", "Bilinmiyor")
        print(f"🎉 Chat ID bulundu!")
        print(f"👤 Kullanıcı: {first_name}")
        print(f"💬 Chat ID: {chat_id}")
        return chat_id
    else:
        print("\n❌ Henüz mesaj bulunamadı!")
        print("📝 Lütfen botunuza gidip şu adımları takip edin:")
        print("1. Botunuzu açın: @" + bot_name)
        print("2. /start yazın veya merhaba deyin")
        print("3. Bu programı tekrar çalıştırın")
        return None

if __name__ == "__main__":
    print("=" * 50)
    print("🔐 TELEGRAM CHAT ID ALMA ARACI")
    print("=" * 50)
    
    # Tokeni buraya yaz
    YOUR_TOKEN = "BURAYA_TOKENINI_YAZ"
    
    if YOUR_TOKEN == "BURAYA_TOKENINI_YAZ":
        print("\n⚠️  Lütfen tokenini YUKARIYA yaz!")
        token = input("🤖 Tokenini buraya yapıştır: ").strip()
    else:
        token = YOUR_TOKEN
    
    get_chat_id(token)
    
    input("\n⏎ Çıkmak için Enter'a bas...")