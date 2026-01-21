import discord
from discord.ext import commands
from database.db import cursor, conn

class ReactionRoles(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.Cog.listener()
    async def on_raw_reaction_add(self, payload):
        if payload.user_id == self.bot.user.id:
            return

        cursor.execute(
            "SELECT role_id FROM reaction_roles WHERE message_id=? AND emoji=?",
            (payload.message_id, str(payload.emoji))
        )
        row = cursor.fetchone()
        if not row:
            return

        guild = self.bot.get_guild(payload.guild_id)
        if not guild:
            return

        member = guild.get_member(payload.user_id)
        role = guild.get_role(row[0])

        if member and role:
            await member.add_roles(role)

    @commands.Cog.listener()
    async def on_raw_reaction_remove(self, payload):
        cursor.execute(
            "SELECT role_id FROM reaction_roles WHERE message_id=? AND emoji=?",
            (payload.message_id, str(payload.emoji))
        )
        row = cursor.fetchone()
        if not row:
            return

        guild = self.bot.get_guild(payload.guild_id)
        if not guild:
            return

        member = guild.get_member(payload.user_id)
        role = guild.get_role(row[0])

        if member and role:
            await member.remove_roles(role)

async def setup(bot):
    await bot.add_cog(ReactionRoles(bot))
