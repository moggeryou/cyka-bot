import requests
from flask import Flask

app = Flask(__name__)

BOT_TOKEN = '8836968982:AAH_Hoa6mAA3ZVbNwzMjKtvFwBKBKNTxSRY'
TELEGRAM_API = f'https://api.telegram.org/bot{BOT_TOKEN}'

# ===== ТЕСТОВЫЙ КАНАЛ =====
TEST_CHANNEL = '@Honest_1VPN'
TEST_MESSAGE = "🐛 Тестовый пост от червячка! Если ты это видишь — бот работает!"

def send_test_post():
    print("📤 ПЫТАЮСЬ ОТПРАВИТЬ ТЕСТОВЫЙ ПОСТ...")
    try:
        url = f'{TELEGRAM_API}/sendMessage'
        payload = {'chat_id': TEST_CHANNEL, 'text': TEST_MESSAGE}
        response = requests.post(url, json=payload, timeout=10)
        print(f"✅ РЕЗУЛЬТАТ: {response.status_code}")
        print(f"📄 ОТВЕТ: {response.text}")
    except Exception as e:
        print(f"❌ ОШИБКА: {e}")

@app.route('/')
def home():
    return "Бот работает! Проверь логи и канал."

# ===== ОТПРАВЛЯЕМ ПОСТ СРАЗУ ПРИ ЗАПУСКЕ =====
print("🚀 ЗАПУСК БОТА. ОТПРАВЛЯЮ ТЕСТОВЫЙ ПОСТ...")
send_test_post()

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
