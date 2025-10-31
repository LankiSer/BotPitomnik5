import telebot
from handlers import register_handlers

bot = telebot.TeleBot("8406975513:AAFXp5vS5KBXsa6wMqH95QW10IKwy4DGnnE")

# Регистрируем все обработчики
register_handlers(bot)

# Запуск бота
bot.polling(none_stop=True)