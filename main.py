from pyrogram import Client, filters
from vars import Var

bot = Client(
    "my_uploader_bot",
    api_id=Var.API_ID,
    api_hash=Var.API_HASH,
    bot_token=Var.BOT_TOKEN
)

@bot.on_message(filters.command("start") & filters.private)
async def start(bot, message):
    await message.reply_text(f"Namaste Bhai! Main zinda hoon. Mujhe koi link ya txt file bhejo.")

print("Bot is Starting...")
bot.run()
