import discord
from discord.ext import commands
from subclass import Nyte
from sqlmodel import Session
from models import GuildSettings

class ConfigurationCog(commands.Cog):

    def __init__(self, bot: Nyte):
        self.bot = bot

    config_group = discord.SlashCommandGroup(
        name='config',
        description='Guild Specifc Bot Configuration Commands',
        default_member_permissions=discord.Permissions(administrator=True),
        contexts=discord.InteractionContextType.guild
    )

    @config_group.command(name='moderation_channel', description='Sets the channel to send logs of moderation commands.')
    async def moderation_channel(self, ctx: discord.ApplicationContext, channel: discord.TextChannel):

        try:
            with Session(self.bot.engine) as session:
                assert ctx.guild is not None
                settings = session.get(GuildSettings, ctx.guild.id)
                if settings is None:
                    settings = GuildSettings(guild_id=ctx.guild.id)

                settings.moderation_channel = channel.id

                session.add(settings)
                session.commit()

            await ctx.respond('Successfully Changed The Moderation Log Channel :)', ephemeral=True)

        except Exception as Error:
            await ctx.respond(f'Error: {Error}')

def setup(bot: Nyte):
    bot.add_cog(ConfigurationCog(bot))