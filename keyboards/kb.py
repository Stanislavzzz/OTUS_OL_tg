from aiogram.types import KeyboardButton, ReplyKeyboardMarkup


button_1 = KeyboardButton(text='/start')
button_2 = KeyboardButton(text='stop')
button_3 = KeyboardButton(text='/fox')
button_4 = KeyboardButton(text='казино')
button_5 = KeyboardButton(text='Привет!')

keyboard = [
    [button_1, button_2, button_3],
    [button_4, button_5],
]

kb1 = ReplyKeyboardMarkup(keyboard=keyboard, resize_keyboard=True)