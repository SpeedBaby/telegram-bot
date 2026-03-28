from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ContextTypes
from pyfiglet import Figlet
from art import text2art

from utils.parser import parse_csv, parse_key_value, to_markdown_table, to_ascii_table, get_text_stats, word_frequency
from utils.charts import create_bar_chart, create_pie_chart, create_ascii_bar


def get_main_menu():
    keyboard = [
        [InlineKeyboardButton("📊 Таблица Markdown", callback_data="table")],
        [InlineKeyboardButton("📋 Таблица ASCII", callback_data="asciitable")],
        [InlineKeyboardButton("📈 Столбчатая диаграмма", callback_data="bar")],
        [InlineKeyboardButton("🥧 Круговая диаграмма", callback_data="pie")],
        [InlineKeyboardButton("📝 Статистика текста", callback_data="stats")],
        [InlineKeyboardButton("📈 Частота слов", callback_data="freq")],
        [InlineKeyboardButton("🎨 ASCII арт", callback_data="ascii")],
        [InlineKeyboardButton("❓ Помощь", callback_data="help")],
    ]
    return InlineKeyboardMarkup(keyboard)


async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    welcome = """👋 <b>Привет! Я Text2Visual бот</b>

Я помогу тебе преобразовать текст в красивые визуальные форматы.

Выбери действие с помощью кнопок ниже 👇"""
    await update.message.reply_text(welcome, parse_mode='HTML', reply_markup=get_main_menu())


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    help_text = """📖 <b>Помощь</b>

<b>📊 Таблицы:</b>
• Markdown таблица - для форумов и README
• ASCII таблица - красивое оформление

<b>📈 Диаграммы:</b>
• Столбчатая - сравнение значений
• Круговая - доли в процентах

<b>📝 Анализ текста:</b>
• Статистика - символы, слова, строки
• Частота слов - топ повторяющихся слов

<b>🎨 ASCII арт:</b>
• Превращает текст в баннер

<b>Форматы данных:</b>
• CSV: значение1,значение2,значение3
• Pipe: колонка1|колонка2|колонка3
• Диаграммы: название:число

<i>Введи данные после выбора функции</i>"""
    
    keyboard = [[InlineKeyboardButton("◀️ Назад", callback_data="back")]]
    await update.message.reply_text(help_text, parse_mode='HTML', reply_markup=InlineKeyboardMarkup(keyboard))


async def table_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    context.user_data['mode'] = 'table'
    
    await query.edit_message_text(
        "📊 <b>Таблица Markdown</b>\n\n"
        "Отправь данные в формате:\n"
        "<code>Заголовок1,Заголовок2\n"
        "Значение1,Значение2</code>\n\n"
        "Пример:\n"
        "<code>Имя,Возраст,Город\n"
        "Иван,25,Москва\n"
        "Анна,30,СПб</code>",
        parse_mode='HTML',
        reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("◀️ Назад", callback_data="back")]])
    )


async def asciitable_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    context.user_data['mode'] = 'asciitable'
    
    await query.edit_message_text(
        "📋 <b>Таблица ASCII</b>\n\n"
        "Отправь данные в формате:\n"
        "<code>Заголовок1,Заголовок2\n"
        "Значение1,Значение2</code>\n\n"
        "Пример:\n"
        "<code>Имя,Возраст\n"
        "Иван,25\n"
        "Анна,30</code>",
        parse_mode='HTML',
        reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("◀️ Назад", callback_data="back")]])
    )


async def bar_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    context.user_data['mode'] = 'bar'
    
    await query.edit_message_text(
        "📈 <b>Столбчатая диаграмма</b>\n\n"
        "Отправь данные в формате:\n"
        "<code>название:число,название:число</code>\n\n"
        "Пример:\n"
        "<code>Яблоки:30,Груши:25,Бананы:40</code>",
        parse_mode='HTML',
        reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("◀️ Назад", callback_data="back")]])
    )


async def pie_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    context.user_data['mode'] = 'pie'
    
    await query.edit_message_text(
        "🥧 <b>Круговая диаграмма</b>\n\n"
        "Отправь данные в формате:\n"
        "<code>название:число,название:число</code>\n\n"
        "Пример:\n"
        "<code>Кошки:40,Собаки:60</code>",
        parse_mode='HTML',
        reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("◀️ Назад", callback_data="back")]])
    )


async def stats_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    context.user_data['mode'] = 'stats'
    
    await query.edit_message_text(
        "📝 <b>Статистика текста</b>\n\n"
        "Отправь любой текст для анализа.\n\n"
        "Покажу:\n"
        "• Количество символов\n"
        "• Количество слов\n"
        "• Количество строк",
        parse_mode='HTML',
        reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("◀️ Назад", callback_data="back")]])
    )


async def freq_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    context.user_data['mode'] = 'freq'
    
    await query.edit_message_text(
        "📈 <b>Частота слов</b>\n\n"
        "Отправь текст для анализа.\n\n"
        "Покажу топ-10 самых частых слов.",
        parse_mode='HTML',
        reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("◀️ Назад", callback_data="back")]])
    )


async def ascii_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    context.user_data['mode'] = 'ascii'
    
    await query.edit_message_text(
        "🎨 <b>ASCII арт</b>\n\n"
        "Отправь текст (до 20 символов)\n"
        "для создания баннера.",
        parse_mode='HTML',
        reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("◀️ Назад", callback_data="back")]])
    )


async def back_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    context.user_data.clear()
    
    welcome = """👋 <b>Главное меню</b>

Выбери действие 👇"""
    await query.edit_message_text(welcome, parse_mode='HTML', reply_markup=get_main_menu())


async def handle_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    mode = context.user_data.get('mode')
    
    if not mode:
        await update.message.reply_text(
            "👋 Нажми /start для начала работы",
            reply_markup=get_main_menu()
        )
        return
    
    try:
        if mode == 'table':
            data = parse_csv(text)
            result = to_markdown_table(data)
            if len(result) > 4096:
                await update.message.reply_text("❌ Слишком много данных")
            else:
                await update.message.reply_text(f"```\n{result}\n```", parse_mode='MarkdownV2')
        
        elif mode == 'asciitable':
            data = parse_csv(text)
            result = to_ascii_table(data)
            if len(result) > 4096:
                await update.message.reply_text("❌ Слишком много данных")
            else:
                await update.message.reply_text(f"```\n{result}\n```")
        
        elif mode == 'bar':
            data = parse_key_value(text)
            if not data:
                await update.message.reply_text(
                    "❌ Не могу распознать данные.\n"
                    "Формат: название:число,название:число"
                )
                return
            chart = create_bar_chart(data)
            await update.message.reply_photo(photo=chart, caption="📈 Готово!")
        
        elif mode == 'pie':
            data = parse_key_value(text)
            if not data:
                await update.message.reply_text(
                    "❌ Не могу распознать данные.\n"
                    "Формат: название:число,название:число"
                )
                return
            chart = create_pie_chart(data)
            await update.message.reply_photo(photo=chart, caption="🥧 Готово!")
        
        elif mode == 'stats':
            stats = get_text_stats(text)
            result = "📊 <b>Статистика текста:</b>\n\n"
            for key, value in stats.items():
                result += f"• {key}: <code>{value}</code>\n"
            await update.message.reply_text(result, parse_mode='HTML')
        
        elif mode == 'freq':
            freq = word_frequency(text)
            if not freq:
                await update.message.reply_text(
                    "❌ Недостаточно слов (нужны слова от 3+ символов)"
                )
                return
            result = "📈 <b>Частота слов (Топ-10):</b>\n\n"
            for i, (word, count) in enumerate(freq, 1):
                bar = "█" * min(count, 20)
                result += f"{i}. {word}: <code>{count}</code> {bar}\n"
            await update.message.reply_text(result, parse_mode='HTML')
        
        elif mode == 'ascii':
            if len(text) > 20:
                await update.message.reply_text("❌ Слишком длинный текст (макс 20 символов)")
                return
            figlet = Figlet(font='slant')
            art = figlet.renderText(text)
            if len(art) > 4096:
                art = text2art(text, font='block')
            await update.message.reply_text(f"```\n{art}\n```")
        
        await update.message.reply_text(
            "Выбери следующее действие 👇",
            reply_markup=get_main_menu()
        )
        context.user_data['mode'] = None
        
    except Exception as e:
        await update.message.reply_text(f"❌ Ошибка: {str(e)}")
