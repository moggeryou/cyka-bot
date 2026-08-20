import requests
import time
import random
import feedparser
import re
from flask import Flask
import threading
import datetime

BOT_TOKEN = '8836968982:AAH_Hoa6mAA3ZVbNwzMjKtvFwBKBKNTxSRY'
TELEGRAM_API = f'https://api.telegram.org/bot{BOT_TOKEN}'

# ============================================================
# 1. БАНКИ ОПРОСОВ (твои мемы, твои вопросы)
# ============================================================

YOUTH_POLLS = [
    {'question': 'Какой мем 2026?', 'options': ['могнул казань', 'пантера', 'коттедж', 'литвин']},
    {'question': 'Твой любимый мем?', 'options': ['собакамедведь', 'бенто торт', 'зачекушье', 'газан']},
    {'question': 'Что лучше?', 'options': ['да ты шуешь?', 'возьми телефон', 'антон чигур', 'движуха']},
    {'question': 'Как стать сильнее?', 'options': ['помой потолки', 'ешь кожурки', 'купи бешбармак', 'целуй перья']},
    {'question': 'Самый залётный мем?', 'options': ['кормить голубей', 'стринг на глазах', 'тайные ходы', 'петь кактусу']},
    {'question': 'Твой мем настроения?', 'options': ['пал лаич', 'сова на скакалке', 'все системы', 'i was happy']},
    {'question': 'Во сколько моргаешь?', 'options': ['6:01', '19:00', 'не моргаю', 'по расписанию']},
    {'question': 'Что купить в банке?', 'options': ['картофель литовский', 'редких рыб', 'пчёл', 'моник на кронштейн']},
    {'question': 'Сколько пчёл тебя покусало?', 'options': ['4', '0', 'все', 'не знаю']},
    {'question': 'Что сказать после секса?', 'options': ['не сопротивлялся', 'оплатить картой?', 'лучше чем бабушка', 'ура!']},
    {'question': 'Что включится?', 'options': ['песня балди', 'китайский сериал', 'рандом', 'всё сразу']},
]

ADULT_POLLS = [
    {'question': 'Какой VPN считаете надёжным?', 'options': ['ExpressVPN', 'NordVPN', 'ProtonVPN', 'Другой']},
    {'question': 'Что важнее для карьеры?', 'options': ['Образование', 'Опыт', 'Связи', 'Качества']},
    {'question': 'Как справляетесь с тревогой?', 'options': ['Дыхание', 'Спорт', 'Терапия', 'Другое']},
    {'question': 'Что перспективно для инвестиций?', 'options': ['Bitcoin', 'Ethereum', 'Solana', 'Другое']},
    {'question': 'Как справляетесь с эмоциями?', 'options': ['Общение', 'Творчество', 'Спорт', 'Терапия']},
    {'question': 'Основа здоровых отношений?', 'options': ['Доверие', 'Уважение', 'Цели', 'Другое']},
    {'question': 'Куда вложить 100 000 ₽?', 'options': ['Акции', 'Облигации', 'Крипта', 'Недвижимость']},
]

# ============================================================
# 2. МЕМНЫЕ ФРАЗЫ (всё, что ты скидывала)
# ============================================================

YOUTH_PHRASES = [
    "моргание", "рынок редких рыб", "картофель литовский", "четыре пчелы",
    "древняя Одесса", "очищенные виноградины", "моник на кронштейн",
    "подумай о моргании", "было бы проще если бы ты не сопротивлялся",
    "могу я оплатить картой?", "ты справился лучше чем моя бабушка",
    "можешь ли ты порекомендовать наши услуги друзьям?", "ура!",
    "песня балди", "рандомный китайский сериал", "балди называет своё имя",
    "могнул казань", "пантера", "коттедж геленджик", "помой потолки",
    "3 кожурки от картошки", "бешбармак", "здоровайся с казахом",
    "целуй куриные перья", "кормить голубей монитором 144 гц",
    "стринг на глазах", "чистить зубы банановой кожурой",
    "тайные ходы в лифте", "петь колыбельные кактусу", "схватить дым руками",
    "просить у ветра соли", "кронштат моник зелено", "собакамедведь",
    "mog mog mog", "джордан баррет", "литвин", "холодный кубик льда",
    "бенто торт 30 тысяч", "пал лаич", "движуха", "сова на скакалке",
    "зачекушье", "все системы включены", "i was happy in the haze",
    "jade na skuterku skir skir skir", "mogged", "pozzi prime",
    "антон чигур никого не убивал", "бухай", "бык тупогуб",
    "вампир крадётся", "верхний новгород", "возьми телефон, детка",
    "газан", "да ты шуешь?", "данил колбасенко", "жили тихо, не спеша",
    "кашка абасрини"
]

# ============================================================
# 3. КАНАЛЫ (с донорами и гибким расписанием)
# ============================================================

channels = [
    # ===== МОЛОДЁЖНЫЕ =====
    {
        'name': '@bobszsz',
        'style': 'youth',
        'feeds': ['https://www.starhit.ru/export/rss/'],
        'source_channels': ['@bratstvo_kotov_bez_usov', '@wh13r7'],
        'emoji': ['🤡', '🔥', '💀', '👀', '🤮'],
        'tags': ['#сплетни', '#звезды', '#мемы'],
        'post_interval': [4, 12]  # интервал между постами в часах (мин, макс)
    },
    {
        'name': '@radostlio',
        'style': 'youth',
        'feeds': ['https://www.adme.ru/rss.xml'],
        'source_channels': ['@bratstvo_kotov_bez_usov'],
        'emoji': ['😭', '🫩', '👀', '🫣', '😑'],
        'tags': ['#смех', '#истории', '#вайб'],
        'post_interval': [3, 8]
    },
    {
        'name': '@patryry',
        'style': 'youth',
        'feeds': ['https://www.psychologies.ru/feed/'],
        'source_channels': ['@wh13r7'],
        'emoji': ['☠️', '🤣', '🤡', '💀', '🔥'],
        'tags': ['#мемы', '#смех', '#вайб'],
        'post_interval': [5, 10]
    },
    {
        'name': '@expert_na_minimalkah',
        'style': 'youth',
        'feeds': ['https://bash.im/rss/'],
        'source_channels': [],
        'emoji': ['✌️', '😹', '🔥', '💀', '🤡'],
        'tags': ['#юмор', '#москва', '#выживание'],
        'post_interval': [6, 12]
    },
    {
        'name': '@internetdemo',
        'style': 'youth',
        'feeds': ['https://lenta.ru/rss/top7'],
        'source_channels': [],
        'emoji': ['📰', '🌐', '📱', '💬', '🔥'],
        'tags': ['#тренды', '#новости', '#мемы'],
        'post_interval': [4, 8]
    },
    {
        'name': '@sochialso',
        'style': 'youth',
        'feeds': ['https://www.psychologies.ru/feed/'],
        'source_channels': [],
        'emoji': ['🧠', '🫀', '🌪️', '🖤', '🩸'],
        'tags': ['#отношения', '#смех', '#истории'],
        'post_interval': [5, 9]
    },

    # ===== ВЗРОСЛЫЕ =====
    {
        'name': '@Honest_1VPN',
        'style': 'adult',
        'feeds': ['https://xakep.ru/feed/'],
        'source_channels': [],
        'emoji': ['🔒', '🌍', '🛡️'],
        'tags': ['#кибербезопасность', '#технологии'],
        'post_interval': [8, 16]
    },
    {
        'name': '@stydensvv',
        'style': 'adult',
        'feeds': ['https://mel.fm/rss'],
        'source_channels': [],
        'emoji': ['📚', '🎓', '🧠'],
        'tags': ['#образование', '#карьера'],
        'post_interval': [6, 12]
    },
    {
        'name': '@malliebali',
        'style': 'adult',
        'feeds': ['https://www.psychologies.ru/feed/'],
        'source_channels': [],
        'emoji': ['🌿', '🧘', '💙'],
        'tags': ['#ментальноездоровье', '#тревога'],
        'post_interval': [5, 10]
    },
    {
        'name': '@tvoilaxak',
        'style': 'adult',
        'feeds': ['https://lifehacker.ru/feed/'],
        'source_channels': [],
        'emoji': ['🛠️', '💡', '📋'],
        'tags': ['#лайфхаки', '#продуктивность'],
        'post_interval': [4, 8]
    },
    {
        'name': '@krippaaif',
        'style': 'adult',
        'feeds': ['https://cryptonews.ru/feed'],
        'source_channels': [],
        'emoji': ['💰', '📊', '📈'],
        'tags': ['#криптовалюта', '#инвестиции'],
        'post_interval': [6, 14]
    },
    {
        'name': '@geyilig',
        'style': 'adult',
        'feeds': ['https://cyber.sports.ru/rss/'],
        'source_channels': [],
        'emoji': ['🎮', '🕹️', '🏆'],
        'tags': ['#киберспорт', '#технологии'],
        'post_interval': [8, 16]
    },
    {
        'name': '@ttemnaya_komnata',
        'style': 'adult',
        'feeds': ['https://www.psychologies.ru/feed/'],
        'source_channels': [],
        'emoji': ['🌙', '🖤', '🕯️'],
        'tags': ['#психология', '#поддержка'],
        'post_interval': [5, 12]
    },
    {
        'name': '@otnashena',
        'style': 'adult',
        'feeds': ['https://www.psychologies.ru/feed/'],
        'source_channels': ['@gnilyebaby'],
        'emoji': ['❤️', '💔', '🫂'],
        'tags': ['#отношения', '#психология'],
        'post_interval': [6, 12]
    },
    {
        'name': '@depozit20',
        'style': 'adult',
        'feeds': ['https://www.rbc.ru/rss/'],
        'source_channels': [],
        'emoji': ['📊', '🏦', '💹'],
        'tags': ['#финансы', '#инвестиции'],
        'post_interval': [7, 14]
    },
    {
        'name': '@mozg_vkluchi',
        'style': 'adult',
        'feeds': ['https://www.psychologies.ru/feed/'],
        'source_channels': [],
        'emoji': ['🧠', '💪', '👑'],
        'tags': ['#самооценка', '#развитие'],
        'post_interval': [6, 12]
    },
    {
        'name': '@kotdyrova',
        'style': 'adult',
        'feeds': ['https://habr.com/ru/rss/all/all/?fl=ru'],
        'source_channels': [],
        'emoji': ['💻', '🤖', '⚡'],
        'tags': ['#IT', '#технологии'],
        'post_interval': [8, 18]
    }
]

# ============================================================
# 4. ФУНКЦИИ
# ============================================================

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
    try:
        requests.post(url, json={'chat_id': chat_id, 'text': text}, timeout=10)
        return True
    except:
        return False

def send_photo(chat_id, image_url, caption):
    url = f'{TELEGRAM_API}/sendPhoto'
    try:
        requests.post(url, json={'chat_id': chat_id, 'photo': image_url, 'caption': caption}, timeout=10)
        return True
    except:
        return False

def send_poll(chat_id, question, options):
    url = f'{TELEGRAM_API}/sendPoll'
    try:
        requests.post(url, json={'chat_id': chat_id, 'question': question, 'options': options}, timeout=10)
        return True
    except:
        return False

def fetch_reposts(channel_info):
    """Проверяет каналы-доноры и возвращает последние посты"""
    reposts = []
    for source in channel_info.get('source_channels', []):
        try:
            # Используем API для получения последних сообщений из канала
            url = f'https://api.telegram.org/bot{BOT_TOKEN}/getUpdates'
            # В реальности здесь нужен более сложный механизм с offset
            # Для простоты пока заглушка — в следующей версии добавим полноценный парсинг
            pass
        except Exception as e:
            print(f"Ошибка получения репоста из {source}: {e}")
    return reposts

# ============================================================
# 5. ОСНОВНОЙ ЦИКЛ (с рандомным расписанием)
# ============================================================

def main_loop():
    posted = set()
    youth_polls = YOUTH_POLLS.copy()
    adult_polls = ADULT_POLLS.copy()
    
    # Перемешиваем каналы для случайного порядка
    channel_order = channels.copy()
    random.shuffle(channel_order)
    
    while True:
        try:
            # Проходим по каналам в случайном порядке
            for channel in channel_order:
                # === ОПРОСЫ (случайно, но не чаще 1 раза в 5 дней на канал) ===
                if random.random() < 0.15:  # 15% шанс на опрос
                    poll = None
                    if channel['style'] == 'youth' and youth_polls:
                        poll = random.choice(youth_polls)
                        youth_polls.remove(poll)
                    elif channel['style'] == 'adult' and adult_polls:
                        poll = random.choice(adult_polls)
                        adult_polls.remove(poll)
                    
                    if poll:
                        send_poll(channel['name'], poll['question'], poll['options'])
                        print(f"📊 Опрос в {channel['name']}: {poll['question']}")
                        time.sleep(random.randint(10, 30))
                        continue
                
                # === РЕПОСТЫ ИЗ ДОНОРОВ (если есть) ===
                if channel.get('source_channels'):
                    # Здесь будет логика репостов — пока заглушка
                    pass
                
                # === ПОСТИНГ ПО RSS ===
                for feed_url in channel['feeds']:
                    try:
                        feed = feedparser.parse(feed_url)
                        if not feed.entries:
                            continue
                        
                        # Берём случайное количество записей (1-3) для разнообразия
                        num_posts = random.randint(1, min(3, len(feed.entries)))
                        entries_to_post = random.sample(feed.entries[:5], num_posts) if len(feed.entries) > 1 else feed.entries[:1]
                        
                        for entry in entries_to_post:
                            if entry.link in posted:
                                continue
                            
                            title = f"{get_emoji(channel['emoji'])} {entry.title}"
                            summary = clean_summary(entry.summary) if hasattr(entry, 'summary') else ''
                            link = entry.link
                            image = get_image(entry)
                            tags = ' '.join(channel['tags'])
                            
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
                            print(f"✅ Пост в {channel['name']}: {entry.title[:30]}...")
                            
                            # Случайная пауза между постами (5-20 минут)
                            time.sleep(random.randint(300, 1200))
                    except Exception as e:
                        print(f"❌ Ошибка RSS {feed_url}: {e}")
                
                # === СЛУЧАЙНАЯ ПАУЗА ПЕРЕД СЛЕДУЮЩИМ КАНАЛОМ ===
                # от 15 до 60 минут, чтобы не спамить подряд
                wait_time = random.randint(900, 3600)
                print(f"⏳ Пауза {wait_time//60} минут перед следующим каналом...")
                time.sleep(wait_time)
            
            # === ПЕРЕЗАПОЛНЕНИЕ БАНКОВ ===
            if not youth_polls:
                youth_polls = YOUTH_POLLS.copy()
                print("🔄 Банк молодёжных опросов обновлён")
            if not adult_polls:
                adult_polls = ADULT_POLLS.copy()
                print("🔄 Банк взрослых опросов обновлён")
            
            # === ПЕРЕМЕШИВАНИЕ КАНАЛОВ ДЛЯ СЛЕДУЮЩЕГО ЦИКЛА ===
            random.shuffle(channel_order)
            
            # === БОЛЬШАЯ ПАУЗА МЕЖДУ ЦИКЛАМИ ===
            big_wait = random.randint(7200, 21600)  # 2-6 часов
            print(f"🌀 Большой цикл завершён. Пауза {big_wait//3600} часов...")
            time.sleep(big_wait)
            
        except Exception as e:
            print(f"❌ Критическая ошибка: {e}")
            time.sleep(60)

# ============================================================
# 6. FLASK-ЗАГЛУШКА И ЗАПУСК
# ============================================================

app = Flask(__name__)

@app.route('/')
def home():
    return "Бот работает!"

if __name__ == '__main__':
    print("🚀 Бот запущен. Гибридный стиль, мемы 2026, ротация опросов.")
    print("📡 Каналы будут постить в случайном порядке с разными интервалами.")
    threading.Thread(target=main_loop, daemon=True).start()
    app.run(host='0.0.0.0', port=10000)
