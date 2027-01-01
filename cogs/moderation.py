import discord
from discord.ext import commands
from subclass import Nyte
from sqlmodel import Session
from models import Warn, GuildSettings

class ModerationCog(commands.Cog):

    def __init__(self, bot: Nyte):
        self.bot = bot

    @discord.slash_command(
            name="warn",
            description="Warn A User." ,   
    )
    @discord.guild_only()
    @discord.default_permissions(moderate_members=True)
    @commands.has_permissions(moderate_members=True)
    @discord.option("user", discord.User, description="User You Want To Warn")
    @discord.option("proof", discord.User, description="Message/Image Link")
    @discord.option("reason", discord.User, description="Cause of The Infraction")
    async def warn_user(self, ctx: discord.ApplicationContext, user: discord.User, proof: str, reason: str):
        warn = Warn(
            user_id=user.id,
            moderator_id=ctx.user.id,
            proof=proof,
            reason=reason
        )

        detailed_warn = discord.Embed(
            color=discord.Colour.from_rgb(255,255,254),
            title=f'Successfull Warn'
        )
        detailed_warn.add_field(name='User', value=user.mention, inline=True)
        detailed_warn.add_field(name='Moderator', value=ctx.user.mention, inline=True)
        detailed_warn.add_field(name='Proof', value=proof, inline=True)
        detailed_warn.add_field(name='Reason', value=reason)

        smol_warn = detailed_warn.copy()
        smol_warn.remove_field(1)
        smol_warn.remove_field(1)

        with Session(self.bot.engine) as session:
            try:
                session.add(warn)
                session.commit()
                session.refresh(warn)
            except Exception as DatabaseError:
                return await ctx.respond(f'Database Error: {DatabaseError}', ephemeral=True)
            
            assert ctx.guild is not None
            settings = session.get(GuildSettings, ctx.guild.id)

            if settings is None or settings.moderation_channel is None:
                await ctx.respond(embed=smol_warn)
            else:
                try:
                    moderation_channel = await self.bot.fetch_channel(settings.moderation_channel)
                    if isinstance(moderation_channel, discord.TextChannel):
                        await moderation_channel.send(embed=detailed_warn)
                        return await ctx.respond(embed=smol_warn)
                    else:
                        raise Exception
                except Exception:
                    await ctx.respond(embed=smol_warn)

def setup(bot: Nyte):
    bot.add_cog(ModerationCog(bot))