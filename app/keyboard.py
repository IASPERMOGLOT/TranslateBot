from aiogram.types import (ReplyKeyboardMarkup, KeyboardButton,
                           InlineKeyboardMarkup, InlineKeyboardButton)

from aiogram.utils.keyboard import InlineKeyboardBuilder

def languages_keyboard():
    builder = InlineKeyboardBuilder()
    
    languages = [
        ["Русский", "lang_ru"],
        ["English", "lang_en"],
        ["Español", "lang_es"],
        ["Deutsch", "lang_de"],
        ["Français", "lang_fr"],
        ["Georgian", "lang_ka"]
    ]
    
    for text, callback_data in languages:
        builder.button(text=text, callback_data=callback_data)
    
    builder.adjust(2)
    return builder.as_markup()