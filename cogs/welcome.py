import discord
from discord.ext import commands

WELCOME_CHANNEL_ID = 1454444142427115601  # 👈 hoşgeldin kanal ID

class Welcome(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.Cog.listener()
    async def on_member_join(self, member):
        channel = member.guild.get_channel(WELCOME_CHANNEL_ID)
        if not channel:
            return

        msg = await channel.send(
            f"{member.mention} **{member.guild.name}**'na Hoşgeldin 👋"
        )
        await msg.delete(delay=10)

async def setup(bot):
    await bot.add_cog(Welcome(bot))
