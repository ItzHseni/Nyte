import discord
from discord.ext import commands
from subclass import Nyte

class ModerationCog(commands.Cog):

    def __init__(self, bot: Nyte):
        self.bot = bot

    @discord.slash_command(
            name="warn",
            description="Warn A User." ,
            
    )
    async def warn_user(self, ctx: discord.ApplicationContext):
        
        await ctx.respond('')

def setup(bot: Nyte):
    bot.add_cog(ModerationCog(bot))