from telebot import types


def main_menu():
    keyboard = types.InlineKeyboardMarkup()
    keyboard.add(types.InlineKeyboardButton('Кошки', callback_data='menu_cats'))
    keyboard.add(types.InlineKeyboardButton('Собаки', callback_data='menu_dogs'))
    return keyboard


def menu_cats():
    keyboard = types.InlineKeyboardMarkup()
    keyboard.add(types.InlineKeyboardButton('Сфинкс', callback_data='sphinks'))
    keyboard.add(types.InlineKeyboardButton('Сфинкс', callback_data='sphinks'))
    keyboard.add(types.InlineKeyboardButton('Назад', callback_data='back'))
    return keyboard

def menu_dogs():
    keyboard = types.InlineKeyboardMarkup()
    keyboard.add(types.InlineKeyboardButton('Овчарк', callback_data='ovcharka'))
    keyboard.add(types.InlineKeyboardButton('Назад', callback_data='back'))
    return keyboard