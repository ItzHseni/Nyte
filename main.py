import discord
import dotenv
import os
from subclass import Nyte

dotenv.load_dotenv('secrets.env')
bot_token = str(os.getenv("DISCORD_TOKEN"))

bot = Nyte(debug_guilds=[1541756557497340069, 1404424481535033454])

cogs_list = [
    'truthdare',
    'moderation',
    'configuration'
]

for cog in cogs_list:
    bot.load_extension(f'cogs.{cog}')

@bot.event
async def on_ready():
    print(f"{bot.user} is online")

bot.run(bot_token)