import requests
from flask import Flask

app = Flask(__name__)

BOT_TOKEN = '8836968982:AAH_Hoa6mAA3ZVbNwzMjKtvFwBKBKNTxSRY'
TELEGRAM_API = f'https://api.telegram.org/bot{BOT_TOKEN}'

# ===== ТЕСТОВЫЙ КАНАЛ =====
TEST_CHANNEL = '@Honest_1VPN'

# ===== ТЕСТОВОЕ СООБЩЕНИЕ =====
TEST_MESSAGE = "🐛 Тестовый пост от червячка! Если ты это видишь — бот работает!"

def send_post():
    """Отправляет одно тестовое сообщение с полным логированием"""
    print("📤 ВНУТРИ send_post() — функция вызвана!")
    try:
        print(f"📤 Пытаюсь отправить в канал {TEST_CHANNEL}")
        url = f'{TELEGRAM_API}/sendMessage'
        payload = {'chat_id': TEST_CHANNEL, 'text': TEST_MESSAGE}
        response = requests.post(url, json=payload, timeout=10)
        print(f"✅ Результат: {response.status_code}")
        print(f"📄 Ответ: {response.text}")
        return True
    except Exception as e:
        print(f"❌ Ошибка: {e}")
        return False

@app.route('/')
def home():
    print("📤 ЗАПРОС ПОЛУЧЕН! ПЫТАЮСЬ ОТПРАВИТЬ ПОСТ...")
    try:
        send_post()
    except Exception as e:
        print(f"❌ ОШИБКА В home(): {e}")
    return "Тестовый бот работает! 🐛"

if __name__ == '__main__':
    print("🚀 ТЕСТОВЫЙ БОТ ЗАПУЩЕН! ЗАЙДИ НА САЙТ, ЧТОБЫ ОТПРАВИТЬ ПОСТ.")
    app.run(host='0.0.0.0', port=10000)
