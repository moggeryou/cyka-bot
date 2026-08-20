import requests
import time
import random
import feedparser
import re

BOT_TOKEN = '8836968982:AAH_Hoa6mAA3ZVbNwzMjKtvFwBKBKNTxSRY'
TELEGRAM_API = f'https://api.telegram.org/bot{BOT_TOKEN}'

# ===== МЕМНЫЕ ФРАЗЫ ДЛЯ МОЛОДЁЖНОГО СТИЛЯ =====
YOUTH_PHRASES = [
    "😈 ну это просто пушка",
    "🔥 краш дня",
    "💀 я в шоке",
    "👀 ну как так?",
    "🤡 ахахах",
    "🍿 самое вкусное",
    "🫣 я не я",
    "🥴 мои глаза",
    "🧃 вот это вайб",
    "💅 слишком красиво",
    "🎧 звучит как план",
    "🫦 ну краш",
    "👾 читерство",
    "✨ магия",
]

channels = [
    # ===== МОЛОДЁЖНЫЕ (ЮМОР, СПЛЕТНИ, ТРЕНДЫ) =====
    {
        'name': '@bobszsz',
        'style': 'youth',
        'feeds': ['https://www.starhit.ru/export/rss/'],
        'emoji': ['😈', '🔥', '💀', '👀', '🍿'],
        'tags': ['#сплетни', '#звезды', '#хайп'],
        'poll': {'question': 'Кто сегодня в топе кринжа?', 'options': ['Морген', 'Собчак', 'Миро', 'Свой вариант']}
    },
    {
        'name': '@radostlio',
        'style': 'youth',
        'feeds': ['https://www.adme.ru/rss.xml'],
        'emoji': ['😭', '🤡', '👀', '🫣', '🗿'],
        'tags': ['#жиза', '#истории', '#смешно'],
        'poll': {'question': 'Такое было?', 'options': ['Да', 'Нет', 'Почти', 'Стыдно']}
    },
    {
        'name': '@patryry',
        'style': 'youth',
        'feeds': ['https://www.psychologies.ru/feed/'],
        'emoji': ['😂', '🤣', '😭', '💀', '🔥'],
        'tags': ['#мемы', '#кринж', '#жиза'],
        'poll': {'question': 'Мем дня?', 'options': ['Грустный кот', 'Плачущий Джей', 'Белый медведь', 'Лягушка']}
    },
    {
        'name': '@expert_na_minimalkah',
        'style': 'youth',
        'feeds': ['https://bash.im/rss/'],
        'emoji': ['🤪', '😎', '🔥', '💀', '👽'],
        'tags': ['#юмор', '#москва', '#выживание'],
        'poll': {'question': 'Как выжить в Москве?', 'options': ['Кофе', 'Метро', 'Друзья', 'Уехать']}
    },
    {
        'name': '@internetdemo',
        'style': 'youth',
        'feeds': ['https://lenta.ru/rss/top7'],
        'emoji': ['📰', '🌐', '📱', '💬', '🔥'],
        'tags': ['#тренды', '#новости', '#хайп'],
        'poll': {'question': 'Что обсуждают?', 'options': ['Политика', 'Технологии', 'Спорт', 'Скандалы']}
    },
    {
        'name': '@sochialso',
        'style': 'youth',
        'feeds': ['https://www.psychologies.ru/feed/'],
        'emoji': ['🧠', '🫀', '🌪️', '🖤', '🩸'],
        'tags': ['#отношения', '#кринж', '#жиза'],
        'poll': {'question': 'Уровень драмы?', 'options': ['Тишина', 'Средне', 'Высокий', 'Звезда сериала']}
    },
    
    # ===== ВЗРОСЛЫЕ (БИЗНЕС, ПСИХОЛОГИЯ, ТЕХНОЛОГИИ) =====
    {
        'name': '@Honest_1VPN',
        'style': 'adult',
        'feeds': ['https://xakep.ru/feed/'],
        'emoji': ['🔒', '🌍', '🛡️'],
        'tags': ['#кибербезопасность', '#технологии'],
        'poll': {'question': 'Какой VPN считаете надёжным?', 'options': ['ExpressVPN', 'NordVPN', 'ProtonVPN', 'Другой']}
    },
    {
        'name': '@stydensvv',
        'style': 'adult',
        'feeds': ['https://mel.fm/rss'],
        'emoji': ['📚', '🎓', '🧠'],
        'tags': ['#образование', '#карьера'],
        'poll': {'question': 'Что важнее для карьеры?', 'options': ['Образование', 'Опыт', 'Связи', 'Качества']}
    },
    {
        'name': '@malliebali',
        'style': 'adult',
        'feeds': ['https://www.psychologies.ru/feed/'],
        'emoji': ['🌿', '🧘', '💙'],
        'tags': ['#ментальноездоровье', '#тревога'],
        'poll': {'question': 'Как справляетесь с тревогой?', 'options': ['Дыхание', 'Спорт', 'Терапия', 'Другое']}
    },
    {
        'name': '@tvoilaxak',
        'style': 'adult',
        'feeds': ['https://lifehacker.ru/feed/'],
        'emoji': ['🛠️', '💡', '📋'],
        'tags': ['#лайфхаки', '#продуктивность'],
        'poll': {'question': 'Какой метод помогает?', 'options': ['Помодоро', 'Списки', 'Календарь', 'Другое']}
    },
    {
        'name': '@krippaaif',
        'style': 'adult',
        'feeds': ['https://cryptonews.ru/feed'],
        'emoji': ['💰', '📊', '📈'],
        'tags': ['#криптовалюта', '#инвестиции'],
        'poll': {'question': 'Что перспективно?', 'options': ['Bitcoin', 'Ethereum', 'Solana', 'Другое']}
    },
    {
        'name': '@geyilig',
        'style': 'adult',
        'feeds': ['https://cyber.sports.ru/rss/'],
        'emoji': ['🎮', '🕹️', '🏆'],
        'tags': ['#киберспорт', '#технологии'],
        'poll': {'question': 'Какой турнир лучший?', 'options': ['The International', 'League Worlds', 'Major CS', 'Другое']}
    },
    {
        'name': '@ttemnaya_komnata',
        'style': 'adult',
        'feeds': ['https://www.psychologies.ru/feed/'],
        'emoji': ['🌙', '🖤', '🕯️'],
        'tags': ['#психология', '#поддержка'],
        'poll': {'question': 'Как справляетесь с эмоциями?', 'options': ['Общение', 'Творчество', 'Спорт', 'Терапия']}
    },
    {
        'name': '@otnashena',
        'style': 'adult',
        'feeds': ['https://www.psychologies.ru/feed/'],
        'emoji': ['❤️', '💔', '🫂'],
        'tags': ['#отношения', '#психология'],
        'poll': {'question': 'Основа отношений?', 'options': ['Доверие', 'Уважение', 'Цели', 'Другое']}
    },
    {
        'name': '@depozit20',
        'style': 'adult',
        'feeds': ['https://www.rbc.ru/rss/'],
        'emoji': ['📊', '🏦', '💹'],
        'tags': ['#финансы', '#инвестиции'],
        'poll': {'question': 'Куда вложить 100к?', 'options': ['Акции', 'Облигации', 'Крипта', 'Недвижимость']}
    },
    {
        'name': '@mozg_vkluchi',
        'style': 'adult',
        'feeds': ['https://www.psychologies.ru/feed/'],
        'emoji': ['🧠', '💪', '👑'],
        'tags': ['#самооценка', '#развитие'],
        'poll': {'question': 'Как работаете над самооценкой?', 'options': ['Достижения', 'Терапия', 'Окружение', 'Другое']}
    },
    {
        'name': '@kotdyrova',
        'style': 'adult',
        'feeds': ['https://habr.com/ru/rss/all/all/?fl=ru'],
        'emoji': ['💻', '🤖', '⚡'],
        'tags': ['#IT', '#технологии'],
        'poll': {'question': 'Что изменит мир?', 'options': ['ИИ', 'Кванты', 'Метавселенные', 'Другое']}
    }
]

def clean_summary(text):
    return re.sub(r'<[^>]+>', '', text)[:300]

def get_emoji(emojis):
    return random.choice(emojis)

def get_image(entry):
    if 'media_content' in entry:
        return entry.media_content[0].get('url')
    if 'enclosure' in entry:
        return entry.enclosure.get('url')
    return None

def send_message(chat_id, text):
    url = f'{TELEGRAM_API}/sendMessage'
    payload = {'chat_id': chat_id, 'text': text}
    try:
        requests.post(url, json=payload, timeout=10)
        return True
    except:
        return False

def send_photo(chat_id, image_url, caption):
    url = f'{TELEGRAM_API}/sendPhoto'
    payload = {'chat_id': chat_id, 'photo': image_url, 'caption': caption}
    try:
        requests.post(url, json=payload, timeout=10)
        return True
    except:
        return False

def send_poll(chat_id, question, options):
    url = f'{TELEGRAM_API}/sendPoll'
    payload = {'chat_id': chat_id, 'question': question, 'options': options}
    try:
        requests.post(url, json=payload, timeout=10)
        return True
    except:
        return False

def main_loop():
    posted = set()
    while True:
        try:
            for channel in channels:
                if random.random() < 0.12:
                    if 'poll' in channel:
                        send_poll(channel['name'], channel['poll']['question'], channel['poll']['options'])
                        time.sleep(3)
                        continue

                for feed_url in channel['feeds']:
                    try:
                        feed = feedparser.parse(feed_url)
                        for entry in feed.entries[:1]:
                            if entry.link in posted:
                                continue
                            
                            title = f"{get_emoji(channel['emoji'])} {entry.title}"
                            summary = clean_summary(entry.summary) if hasattr(entry, 'summary') else ''
                            link = entry.link
                            image = get_image(entry)
                            tags = ' '.join(channel['tags'])
                            
                            # ===== РАЗНЫЙ ТОН В ЗАВИСИМОСТИ ОТ СТИЛЯ =====
                            if channel['style'] == 'youth':
                                meme = random.choice(YOUTH_PHRASES)
                                text = f"{title}\n\n{summary}\n\n{meme}\n\n🔗 {link}\n\n{tags}"
                            else:
                                text = f"{title}\n\n{summary}\n\nПодробнее: {link}\n\n{tags}"

                            if image:
                                send_photo(channel['name'], image, text)
                            else:
                                send_message(channel['name'], text)

                            posted.add(entry.link)
                            time.sleep(random.randint(5, 10))
                    except Exception as e:
                        print(f"Ошибка RSS {feed_url}: {e}")

            print("✅ Цикл завершён. Ждём 4 часа...")
            time.sleep(14400)
        except Exception as e:
            print(f"❌ Критическая ошибка: {e}")
            time.sleep(60)

if __name__ == '__main__':
    print("🚀 Бот запущен. Гибридный стиль включён.")
    main_loop()
from flask import Flask
import threading

app = Flask(__name__)

@app.route('/')
def home():
    return "Бот работает!"

if __name__ == '__main__':
    # Запускаем бота в отдельном потоке
    threading.Thread(target=main_loop, daemon=True).start()
    # Запускаем Flask-сервер на порту 10000
    app.run(host='0.0.0.0', port=10000)
