import requests
import time
import random
from flask import Flask
import threading

app = Flask(__name__)

BOT_TOKEN = '8836968982:AAH_Hoa6mAA3ZVbNwzMjKtvFwBKBKNTxSRY'
TELEGRAM_API = f'https://api.telegram.org/bot{BOT_TOKEN}'

# ===== ТЕСТОВЫЕ КАНАЛЫ (все твои 17, но мы проверим первый) =====
TEST_CHANNELS = [
    '@Honest_1VPN',
    '@stydensvv',
    '@bobszsz',
    '@radostlio',
    '@sochialso',
    '@malliebali',
    '@tvoilaxak',
    '@krippaaif',
    '@geyilig',
    '@ttemnaya_komnata',
    '@otnashena',
    '@patryry',
    '@depozit20',
    '@expert_na_minimalkah',
    '@mozg_vkluchi',
    '@kotdyrova',
    '@internetdemo'
]

# ===== ТЕСТОВЫЕ СООБЩЕНИЯ =====
TEST_MESSAGES = [
    "🔥 ТЕСТ: Бот работает! Червячок-слезарио в деле!",
    "🐛 Если ты это видишь — значит, мы победили!",
    "🚀 Тестовый пост от червячка. Всё работает!",
    "💀 Мемы 2026: червячки-слезарио на связи!",
]

def send_test_post():
    """Отправляет случайное тестовое сообщение в первый канал"""
    try:
        channel = random.choice(TEST_CHANNELS)
        text = random.choice(TEST_MESSAGES)
        url = f'{TELEGRAM_API}/sendMessage'
        payload = {'chat_id': channel, 'text': text}
        response = requests.post(url, json=payload, timeout=10)
        print(f"✅ Тестовый пост в {channel}: {response.status_code}")
        return True
    except Exception as e:
        print(f"❌ Ошибка тестового поста: {e}")
        return False

def test_loop():
    """Быстрый цикл — постит каждые 5 минут, без засыпания на 4 часа"""
    print("🔄 Тестовый цикл запущен! Посты будут каждые 5 минут.")
    
    # Сразу отправляем первый пост
    send_test_post()
    
    # Затем постим каждые 5 минут
    while True:
        time.sleep(300)  # 5 минут
        send_test_post()

# ===== FLASK-ЗАГЛУШКА =====
@app.route('/')
def home():
    return "Тестовый бот работает! 🐛"

if __name__ == '__main__':
    print("🚀 ТЕСТОВЫЙ БОТ ЗАПУЩЕН! ПОСТЫ КАЖДЫЕ 5 МИНУТ.")
    # Запускаем тестовый цикл в фоне
    threading.Thread(target=test_loop, daemon=True).start()
    # Запускаем Flask для Render
    app.run(host='0.0.0.0', port=10000)
