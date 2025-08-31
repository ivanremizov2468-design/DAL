import discord
from discord.ext import commands
import random
import json
import os

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='!', intents=intents)

# ========== КОМАНДА !урон ==========
@bot.command()
async def урон(ctx, урон_навыка: float, крит_шанс: float, крит_урон: float, защита: float):
    крит_шанс = max(0.0, min(1.0, крит_шанс))
    случился_крит = random.random() < крит_шанс

    if случился_крит:
        множитель = 1 + крит_урон
        текст_крит = "Критический удар!"
    else:
        множитель = 1
        текст_крит = "Без крита."

    множитель_защиты = 1500 / (1500 + защита)
    финальный_урон = урон_навыка * множитель * множитель_защиты

    await ctx.send(
        f"🎯 {текст_крит}\n"
        f"Урон: **{финальный_урон:.2f}**"
    )

# ========== КОМАНДА !ролл ==========

DATA_FILE = 'users.json'

# (тут вставь five_star_items, four_star_items, three_star_items — как выше)

def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    else:
        return {}

def save_data(data):
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

five_star_items = {
    'Валентин': {
        'text': 'Глубоководный воин, с душой на дне морском.',
        'gif': 'https://tenor.com/view/sword-slash-anime-gif-123456'
    },
    'Зила': {
        'text': 'Своевольная девица, умелый мастер и неуклюжий воин.',
        'gif': 'https://tenor.com/view/magic-power-anime-gif-654321'
    },
    'Бернар': {
        'text': 'Носитель креста, алый священник из церкви.',
        'gif': 'https://tenor.com/view/angel-light-gif-111222'
    }
}

four_star_items = {
    'Азурин': {
        'text': 'Страж в цепях, захваченный на веки в свои цепи.',
        'gif': 'https://media.discordapp.net/attachments/1393768223081758872/1393768223387680838/image.png?ex=687e428f&is=687cf10f&hm=8b96b980cbf88a6d23dc3a51f5287c67c695e7f238f11890a9b16bca642ef4a2&=&format=webp&quality=lossless&width=1470&height=1046'
    },
    'Аксель': {
        'text': 'Верная дева,колдовская мелодия звучит в вашей душе.',
        'gif': 'https://media.discordapp.net/attachments/1393769131677061151/1393769132121653390/image.png?ex=687e4368&is=687cf1e8&hm=df04babaf833fb3e3c41021ebc2d1944d8a799d8e26da510aadb99f8131ee585&=&format=webp&quality=lossless&width=494&height=700'
    },
    'Евандрид': {
        'text': 'Хилый художник, восставший из собственного тела феникс.',
        'gif': 'https://media.discordapp.net/attachments/1393769778082087064/1393769778589466726/image.png?ex=687e4402&is=687cf282&hm=d8830adcc6c12d31e26038caaf385f27a973bf48221f5ac80b6e30ff7f039faa&=&format=webp&quality=lossless&width=1096&height=1560'
    }
}

three_star_items = {
    '': {
        'text': 'Старый добрый железный меч... крепкий, но обычный.',
        'gif': 'https://tenor.com/view/boring-sword-gif-101010'
    },
    'Стрела охотника': {
        'text': 'Ваша точность? Под вопросом.',
        'gif': 'https://tenor.com/view/miss-arrow-gif-202020'
    },
    'Старая книга': {
        'text': 'Пыльная книга... возможно с рецептом борща.',
        'gif': 'https://tenor.com/view/old-book-gif-303030'
    }
}


@bot.command()
async def ролл(ctx):
    user_id = str(ctx.author.id)
    data = load_data()

    user_data = data.get(user_id, {'pity4': 0, 'pity5': 0})
    pity4 = user_data['pity4']
    pity5 = user_data['pity5']
    roll = random.uniform(0, 100)

    star = '3★'
    if pity5 + 1 >= 80:
        star = '5★'
    elif pity5 + 1 >= 65:
        chance5 = 0.6 + ((pity5 + 1 - 65) * ((100 - 0.6) / (80 - 65)))
        if roll < chance5:
            star = '5★'
    elif roll < 0.6:
        star = '5★'
    elif pity4 + 1 >= 10:
        star = '4★'
    elif roll < 5.7:
        star = '4★'

    if star == '5★':
        item = random.choice(list(five_star_items.keys()))
        info = five_star_items[item]
        pity5 = 0
        pity4 += 1
    elif star == '4★':
        item = random.choice(list(four_star_items.keys()))
        info = four_star_items[item]
        pity4 = 0
        pity5 += 1
    else:
        item = random.choice(list(three_star_items.keys()))
        info = three_star_items[item]
        pity4 += 1
        pity5 += 1

    data[user_id] = {'pity4': pity4, 'pity5': pity5}
    save_data(data)

    result = (
        f"***❛ ━━━━･ ❪👑{item}👑❫ ･━━━━ ❜***\n\n"
        f"*Вы получили {star} — {item}*\n\n"
        f"_{info['text']}_\n\n"
        f"***❛ ━━━━･ ❪👑{item}👑❫ ･━━━━ ❜***\n\n"
        f"{info['gif']}"
    )

    await ctx.send(result)

# ========== Бот готов к запуску ==========
@bot.event
async def on_ready():
    print(f'Бот {bot.user} подключен и готов!')

bot.run('MTM5MzYzMjU3MjkyNzYzOTYyMg.G1Cg4K.MFojBkX3EGiriWaiDwkbNWTiHKmbyBho5t9uDk')
