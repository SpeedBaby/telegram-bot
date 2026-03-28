import logging
import os
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, MessageHandler, filters
from config import BOT_TOKEN
from handlers.commands import (
    start_command, table_handler, asciitable_handler, bar_handler,
    pie_handler, stats_handler, freq_handler, ascii_handler,
    back_handler, handle_text
)

logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

logger = logging.getLogger(__name__)


def main():
    if not BOT_TOKEN:
        logger.error("BOT_TOKEN не найден!")
        logger.info("Создай файл .env с BOT_TOKEN")
        return

    app = ApplicationBuilder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start_command))
    app.add_handler(CommandHandler("help", start_command))
    
    app.add_handler(CallbackQueryHandler(table_handler, pattern="^table$"))
    app.add_handler(CallbackQueryHandler(asciitable_handler, pattern="^asciitable$"))
    app.add_handler(CallbackQueryHandler(bar_handler, pattern="^bar$"))
    app.add_handler(CallbackQueryHandler(pie_handler, pattern="^pie$"))
    app.add_handler(CallbackQueryHandler(stats_handler, pattern="^stats$"))
    app.add_handler(CallbackQueryHandler(freq_handler, pattern="^freq$"))
    app.add_handler(CallbackQueryHandler(ascii_handler, pattern="^ascii$"))
    app.add_handler(CallbackQueryHandler(back_handler, pattern="^back$"))
    
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_text))

    logger.info("Бот запущен!")
    
    mode = os.getenv("MODE", "polling")
    
    if mode == "webhook":
        app.run_webhook(
            listen="0.0.0.0",
            port=int(os.getenv("PORT", 8443)),
            url_path=os.getenv("WEBHOOK_PATH", "webhook"),
            webhook_url=os.getenv("WEBHOOK_URL"),
            cert=os.getenv("CERT_PATH"),
            key=os.getenv("KEY_PATH"),
        )
    else:
        app.run_polling()


if __name__ == '__main__':
    main()
