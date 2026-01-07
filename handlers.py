from aiogram import types
from aiogram.filters import CommandObject
from database import tambah_hutang, bayar_hutang, get_hutang_user, get_all_hutang
from utils import generate_csv
import os

async def cmd_start(message: types.Message):
    await message.answer("Halo! Gua bot pencatat hutang.\n\n"
                         "/catat [nama] [jumlah]\n"
                         "/lunas [nama] [jumlah/total]\n"
                         "/list - Cek semua nunggak\n"
                         "/download [nama] - Ambil CSV")

async def cmd_catat(message: types.Message, command: CommandObject):
    if not command.args or len(command.args.split()) < 2:
        return await message.reply("Salah format! Contoh: /catat Budi 50000")
    
    args = command.args.split()
    nama, jumlah = args[0], args[1]
    tambah_hutang(message.from_user.id, nama, int(jumlah))
    await message.reply(f"✅ Catet: {nama} punya hutang Rp{int(jumlah):,}.")

async def cmd_lunas(message: types.Message, command: CommandObject):
    if not command.args or len(command.args.split()) < 2:
        return await message.reply("Salah format! Contoh: /lunas Budi 20000 atau /lunas Budi total")
    
    args = command.args.split()
    nama, jumlah = args[0], args[1]
    hasil = bayar_hutang(message.from_user.id, nama, jumlah)
    await message.reply(f"👍 Update buat {nama}: {hasil}.")

async def cmd_list(message: types.Message):
    data = get_all_hutang(message.from_user.id)
    if not data:
        return await message.answer("Gak ada yang ngutang sama lu. Aman!")
    
    teks = "📝 **Daftar Penunggak:**\n"
    total_duit = 0
    for nama, total in data:
        teks += f"- {nama.capitalize()}: Rp{total:,}\n"
        total_duit += total
    teks += f"\n💰 **Total Piutang:** Rp{total_duit:,}"
    await message.answer(teks, parse_mode="Markdown")

async def cmd_download(message: types.Message, command: CommandObject):
    nama = command.args
    if not nama:
        return await message.reply("Tulis namanya! Contoh: /download Budi")
    
    data = get_hutang_user(message.from_user.id, nama)
    if not data:
        return await message.reply("Data orang itu gak ada.")
    
    file_path = generate_csv(message.from_user.id, nama, data)
    file = types.FSInputFile(file_path)
    await message.answer_document(file, caption=f"History hutang {nama}")
    os.remove(file_path)