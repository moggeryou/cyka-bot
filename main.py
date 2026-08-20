import requests
import time
import random
import feedparser
import re
import threading

BOT_TOKEN = '8836968982:AAH_Hoa6mAA3ZVbNwzMjKtvFwBKBKNTxSRY'
TELEGRAM_API = f'https://api.telegram.org/bot{BOT_TOKEN}'

# --- ТВОИ КАНАЛЫ С RSS И НАСТРОЙКАМИ ---
channels = [
    {
        'name': '@Honest_1VPN',
        'feeds': ['https://xakep.ru/feed/'],
        'emoji': ['🔐', '🛡️', '🌐', '⚡', '💻'],
        'tags': ['#VPN', '#безопасность', '#технологии'],
        'poll': {'question': 'Какой VPN используете?', 'options': ['ExpressVPN', 'NordVPN', 'ProtonVPN', 'Другой']}
    },
    {
        'name': '@stydensvv',
        'feeds': ['https://mel.fm/rss'],
        'emoji': ['📚', '🎓', '📝', '🧠', '💡'],
        'tags': ['#студент', '#учеба', '#лайфхаки'],
        'poll': {'question': 'Что помогает учиться?', 'options': ['Кофе', 'Четкий план', 'Музыка', 'Сон']}
    },
    {
        'name': '@bobszsz',
        'feeds': ['https://www.starhit.ru/export/rss/'],
        'emoji': ['⭐', '🌟', '💫', '🎬', '🎭'],
        'tags': ['#звезды', '#блогеры', '#новости'],
        'poll': {'question': 'Кто ваш любимый блогер?', 'options': ['Моргенштерн', 'Собчак', 'Лена Миро', 'Другой']}
    },
    {
        'name': '@radostlio',
        'feeds': ['https://www.adme.ru/rss.xml'],
        'emoji': ['👀', '🤔', '😅', '🔥', '💬'],
        'tags': ['#истории', '#жизнь', '#наблюдения'],
        'poll': {'question': 'Случалась ли с вами похожая история?', 'options': ['Да', 'Нет', 'Почти', 'Сейчас расскажу']}
    },
    {
        'name': '@sochialso',
        'feeds': ['https://www.psychologies.ru/feed/'],
        'emoji': ['🧠', '💭', '🌱', '🫂', '🕊️'],
        'tags': ['#психология', '#отношения', '#созависимость'],
        'poll': {'question': 'Сталкивались с созависимостью?', 'options': ['Да', 'Нет', 'В терапии', 'Хочу узнать']}
    },
    {
        'name': '@malliebali',
        'feeds': ['https://www.psychologies.ru/feed/'],
        'emoji': ['🌿', '🧘', '🫂', '🕊️', '💙'],
        'tags': ['#тревога', '#паника', '#поддержка'],
        'poll': {'question': 'Как справляетесь с тревогой?', 'options': ['Дыхание', 'Спорт', 'Терапия', 'Никак']}
    },
    {
        'name': '@tvoilaxak',
        'feeds': ['https://lifehacker.ru/feed/'],
        'emoji': ['🛠️', '💡', '⚡', '🧩', '🔧'],
        'tags': ['#лайфхак', '#советы', '#полезно'],
        'poll': {'question': 'Какой лайфхак помог?', 'options': ['Организация', 'Уборка', 'Кулинария', 'Другой']}
    },
    {
        'name': '@krippaaif',
        'feeds': ['https://cryptonews.ru/feed'],
        'emoji': ['💰', '📈', '🚀', '💎', '📊'],
        'tags': ['#крипта', '#заработок', '#инвестиции'],
        'poll': {'question': 'Что купите в крипте?', 'options': ['Bitcoin', 'Ethereum', 'Solana', 'Мем-койны']}
    },
    {
        'name': '@geyilig',
        'feeds': ['https://cyber.sports.ru/rss/'],
        'emoji': ['🎮', '🕹️', '🔥', '💥', '👾'],
        'tags': ['#стримеры', '#игры', '#киберспорт'],
        'poll': {'question': 'Кого смотрите чаще всех?', 'options': ['Бустер', 'Crystallis', 'Shadow', 'Другой']}
    },
    {
        'name': '@ttemnaya_komnata',
        'feeds': ['https://www.psychologies.ru/feed/'],
        'emoji': ['🌙', '🖤', '🕯️', '💫', '🌌'],
        'tags': ['#депрессия', '#поддержка', '#честность'],
        'poll': {'question': 'Как чувствуете себя сегодня?', 'options': ['Нормально', 'Средне', 'Плохо', 'Не знаю']}
    },
    {
        'name': '@otnashena',
        'feeds': ['https://www.psychologies.ru/feed/'],
        'emoji': ['❤️', '💔', '🫂', '💬', '🌹'],
        'tags': ['#отношения', '#любовь', '#дружба'],
        'poll': {'question': 'Что важнее в отношениях?', 'options': ['Доверие', 'Понимание', 'Страсть', 'Дружба']}
    },
    {
        'name': '@patryry',
        'feeds': [],
        'emoji': ['😂', '🤣', '😅', '🔥', '💀'],
        'tags': ['#мемы', '#кринж', '#юмор'],
        'poll': {'question': 'Какой мем сегодня лучший?', 'options': ['Белый медведь', 'Грустный кот', 'Плачущий Джей', 'Лягушка']}
    },
    {
        'name': '@depozit20',
        'feeds': ['https://www.rbc.ru/rss/'],
        'emoji': ['📊', '💹', '💰', '📈', '🏦'],
        'tags': ['#финансы', '#инвестиции', '#деньги'],
        'poll': {'question': 'Куда вложите 100 000 ₽?', 'options': ['Акции', 'Облигации', 'Крипта', 'Недвижимость']}
    },
    {
        'name': '@expert_na_minimalkah',
        'feeds': ['https://bash.im/rss/'],
        'emoji': ['😂', '🤪', '😎', '🔥', '💀'],
        'tags': ['#юмор', '#москва', '#советы'],
        'poll': {'question': 'Как выжить в Москве?', 'options': ['Кофе', 'Метро', 'Друзья', 'Терпение']}
    },
    {
        'name': '@mozg_vkluchi',
        'feeds': ['https://www.psychologies.ru/feed/'],
        'emoji': ['🧠', '💅', '💕', '👑', '💪'],
        'tags': ['#психология', '#девушки', '#самооценка'],
        'poll': {'question': 'Поднимаете самооценку?', 'options': ['Да', 'Нет', 'Пытаюсь', 'А что это?']}
    },
    {
        'name': '@kotdyrova',
        'feeds': ['https://habr.com/ru/rss/all/all/?fl=ru'],
        'emoji': ['💻', '🖥️', '🤖', '⚡', '🔧'],
        'tags': ['#технологии', '#IT', '#безопасность'],
        'poll': {'question': 'Чего ждать от IT в 2026?', 'options': ['ИИ', 'Квантовые компьютеры', 'Метавселенные', 'Другое']}
    },
    {
        'name': '@internetdemo',
        'feeds': ['https://lenta.ru/rss/top7'],
        'emoji': ['📰', '🌐', '📱', '💬', '🔥'],
        'tags': ['#новости', '#интернет', '#тренды'],
        'poll': {'question': 'Что важнее в новостях?', 'options': ['Политика', 'Технологии', 'Спорт', 'Культура']}
    }
]

# --- ФУНКЦИИ ---
def clean_summary(text):
    return re.sub(r'<[^>]+>', '', text)[:200]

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

# --- ОСНОВНОЙ ЦИКЛ ---
def main_loop():
    posted = set()
    while True:
        try:
            for channel in channels:
                # Иногда отправляем опрос вместо поста
                if random.random() < 0.12:  # 12% шанс
                    if 'poll' in channel:
                        send_poll(channel['name'], channel['poll']['question'], channel['poll']['options'])
                        time.sleep(3)
                        continue

                # Постим из RSS
                for feed_url in channel['feeds']:
                    try:
                        feed = feedparser.parse(feed_url)
                        for entry in feed.entries[:1]:  # Берём первую новую запись
                            if entry.link in posted:
                                continue

                            title = f"{get_emoji(channel['emoji'])} {entry.title}"
                            summary = clean_summary(entry.summary) if hasattr(entry, 'summary') else ''
                            link = entry.link
                            image = get_image(entry)
                            tags = ' '.join(channel['tags'])
                            text = f"{title}\n\n{summary}\n\n🔗 {link}\n\n{tags}"

                            if image:
                                send_photo(channel['name'], image, text)
                            else:
                                send_message(channel['name'], text)

                            posted.add(entry.link)
                            time.sleep(random.randint(3, 7))
                    except Exception as e:
                        print(f"Ошибка RSS {feed_url}: {e}")

            print("✅ Цикл завершён. Ждём 4 часа...")
            time.sleep(14400)  # 4 часа

        except Exception as e:
            print(f"❌ Критическая ошибка в цикле: {e}")
            time.sleep(60)

# --- ЗАПУСК ---
if __name__ == '__main__':
    print("🚀 Бот запущен! Постинг начат.")
    main_loop()
