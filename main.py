from pyrogram import Client, filters
from pyrogram.types import Message
from pyrogram.enums import ChatType, ParseMode
from decouple import config
from time import sleep
from random import uniform
import asyncio
import os
import re
from datetime import datetime
from html import escape
import locale


locale.setlocale(locale.LC_TIME, 'Russian')

username_bot = config('LOGIN')
userbot = Client(
    name=username_bot,
    api_id=config('API_ID'),
    api_hash=config('API_HASH'),
    phone_number=config('PHONE')
)

FORWARD_MAPPING = [
    -1001644929722,
    -1001257174825,
    -1002204043371,
    -1001700922080,
    -1002008940947,
    -1001947692138,
    -1001465202158,
    -1001498868370,
    -1001663124760,
    -1001343076436,
    -1001401278451,
    -1002270111745,
    -1001218462275,
    -1002589018697,
]

# RATING_PATTERN = re.compile(r'\bоцен(?:к[ауеи]|щик|ист|ивать|ять|ю|ил|ят)\b', re.IGNORECASE)

RATING_PATTERN = re.compile(
    r'\b(?:'
    r'оцен(?:к[ауеи]|щик(?:а|и|ов|ами|ах)?|ит(?:е)|ивать(?:ся)?|ять(?:ся)?|ю(?:сь)?|ил(?:а|о|и|ся)?|ят(?:ся)?|очн[а-яё]*|\.?\s?оцен[а-яё]*)'
    r'|недвижим(?:ость|и|остью|остям?и)'
    r'|оценочн(?:ая|ой|ые|ых|ым?и)'
    r'|экспертн(?:ая|ой|ые|ых|ым?и)'
    r'|стоимост(?:ь|и|ью|ей|ям?и)'
    r'|рыночн(?:ая|ой|ые|ых|ым?и)'
    r'|кадастр(?:а|у|ом|е|ов|ам?и)'
    r'|анал[а-яё]*\sнедвижим'
    r'|отчёт\sоб\sоценке'
    r'|отчет\sоб\sоценке'
    r'|стоимость\sнедвижим'
    r'|рыночная\sстоимость'
    r'|экспертная\sоценка'
    r'|оценка\sимущества'
    r'|оценка\sобъект[а-яё]*'
    r'|оценочная\sдеятельность'
    r'|оценка\sдля\sипотеки'
    r'|оценка\sдля\sбанка'
    r'|оценка\sквартир[ыа-яё]*'
    r'|оценка\sземел[ьиа-яё]*'
    r'|оценка\sбизнеса'
    r'|оценка\sактив[а-яё]*'
    r'|оценка\sзалог[а-яё]*'
    r'|оценка\sавтотранспорт'
    r'|оценка\sтехники'
    r'|оценка\sоборудован'
    r'|оценщик\sнедвижим'
    r'|эксперт-оценщик'
    r'|лицензи[а-яё]*\sоценщи'
    r'|сро\sоценщик'
    r'|страхов[а-яё]*\sоцен'
    r'|судебн[а-яё]*\sоцен'
    r'|налогов[а-яё]*\sоцен'
    r'|инвентаризац[а-яё]*\sстоим'
    r'|переоценк[а-яё]*\sактив'
    r'|стоимостн[а-яё]*\sоцен'
    r'|кадастров[а-яё]*\sстоим'
    r'|независим[а-яё]*\sоцен'
    r'|профессиональн[а-яё]*\sоцен'
    r')\b',
    re.IGNORECASE
)

def highlight_matches(text, pattern):
    """Выделяет все совпадения с регулярным выражением жирным шрифтом"""
    if not text:
        return text
    
    def bold_match(match):
        return f'<b><u>{escape(match.group(0))}</u></b>'
    
    return pattern.sub(bold_match, text)

@userbot.on_message(filters.chat(FORWARD_MAPPING) & filters.text)
async def forward_messages(client: Client, message: Message):
    chat_link = None
    if message.chat.username:
        chat_link = f"https://t.me/{message.chat.username}"
    else:
        chat_link = await client.export_chat_invite_link(message.chat.id)

    # target_chat = -1002589018697
    target_chat = 1208126125
    source_chat = message.chat.id

    date = message.date
    formatted_date = date.strftime('%d.%m.%Y в %H:%M, %A')
    
    matches = RATING_PATTERN.findall(message.text)
    if matches:

        highlighted_text = highlight_matches(message.text, RATING_PATTERN)
        
        user_info = escape(message.from_user.first_name)
        if message.from_user.username:
            user_info += f" (@{escape(message.from_user.username)})"
        
        await asyncio.sleep(uniform(1,2))
        
        await client.send_message(
            chat_id=target_chat,
            text=(
                f"{ highlighted_text if highlighted_text else '' }\n\n"
                f"--- &gt; <a href='{ chat_link if chat_link else '' }'> ссылка на чат</a>\n"
                f"<b>{ formatted_date if formatted_date else '' }</b>\n"
                f"<i>{ user_info if user_info else '' }</i>\n"
            ), parse_mode=ParseMode.HTML
        )
    
        if message:
            print(f"Сообщение из {source_chat} переслано в {target_chat} с задержкой, вот его текст:{highlighted_text}")


if __name__ == "__main__":
    print("Бот запущен...")
    try:
        userbot.run()
    except:
        pass

