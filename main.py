import requests
from flask import Flask

app = Flask(__name__)

BOT_TOKEN = '8836968982:AAH_Hoa6mAA3ZVbNwzMjKtvFwBKBKNTxSRY'
TELEGRAM_API = f'https://api.telegram.org/bot{BOT_TOKEN}'

# ===== ТЕСТОВЫЙ КАНАЛ (ТОЛЬКО ОДИН) =====
TEST_CHANNEL = '@Honest_1VPN'  # Можешь заменить на любой свой

# ===== ТЕСТОВОЕ СООБЩЕНИЕ =====
TEST_MESSAGE = "🐛 Тестовый пост от червячка! Если ты это видишь — бот работает!"

def send_post():
    """Отправляет одно тестовое сообщение"""
    print("📤 Отправка тестового поста...")
    try:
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
    # Отправляем пост при первом заходе на сайт
    send_post()
    return "Тестовый бот отработал! Проверь канал и логи."

if __name__ == '__main__':
    print("🚀 Тестовый бот запущен. Пост будет отправлен при первом запросе.")
    app.run(host='0.0.0.0', port=10000)
