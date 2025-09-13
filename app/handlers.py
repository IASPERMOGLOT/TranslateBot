from aiogram import F, Router
from aiogram.filters import CommandStart, Command
from aiogram.types import Message, CallbackQuery

from typing import Dict

from deep_translator import GoogleTranslator

import app.keyboard as kb

router = Router()

message_storage: Dict[int, str] = {} # словарь для временного хранения сообщений


# вылавливает все сообщения пользователей в группе и сохраняет их во временное хранилище
@router.message(F.chat.type.in_({"group", "supergroup"}))
async def add_keyboard_to_all_messages(message: Message):

    if message.from_user.is_bot or not message.text or (message.text and message.text.startswith('/')):
        return

    message_storage[message.message_id] = message.text # сохраняет текст по его id в словарь

    await message.answer(
        'Select language for translation',
        reply_markup=kb.languages_keyboard(),
        reply_to_message_id=message.message_id # ответ на изначальное сообщение
    )

# 
@router.callback_query(F.data.startswith('lang_'))
async def tranclate_message(callback: CallbackQuery):
    lang_id = callback.data.split('_')[1]

    original_message_id = callback.message.reply_to_message.message_id
    original_text = message_storage.get(original_message_id)

    if not original_text:
        return
    
    tranclate_text = GoogleTranslator(source='auto', target=lang_id).translate(text=original_text)

    await callback.message.answer(
        tranclate_text,
        reply_to_message_id=original_message_id
    )