from aiogram import Router, types, F
from aiogram.filters.command import Command
from keyboards.kb import kb1


router = Router()


@router.message(Command('start'))
async def start_command(message: types.Message):
    await message.answer(f'Привет, {message.chat.first_name}!', reply_markup=kb1)


@router.message(Command('fox'))
@router.message(Command('лиса'))
async def fox_command(message: types.Message):
    await message.answer('Привет, Лиса!')


@router.message(F.text)
async def echo(message: types.Message):
    # print(message.text)
    # print(message.chat.first_name)
    await message.answer(message.text)
    if message.text == 'stop':
        await message.answer('Ты хочешь завершить?')
    elif 'крипта' in message.text:
        await message.answer('Это у нас запрещено!')
