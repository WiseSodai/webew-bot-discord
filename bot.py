import discord
from discord.ext import commands

TOKEN = "MTQ4MTA2MjczNTgyNjY1MzI5NQ.GTEzpP.kgDr2iLxQezdO7EyOFKpV7WSPbIrDPjJFWTE3g"

EMOJI_ROLES = {
    "💼": 1480594908267020460,
    "💻": 1480594863756935178,
    "🏢": 1480594937266569236,
    "🖥️": 1480592415533306098,
    "🎨": 1480594669472710777,
    "✏️": 1480594577323851831,
    "🎬": 1480594611796836355,
    "📹": 1480594632302923857,
    "📈": 1480594700388798575,
    "🤖": 1480594718181036257,
    "⚙️": 1480594791237419079,
    "🧩": 1480594823852589211
}

MESSAGE_ID = None

intents = discord.Intents.default()
intents.members = True
intents.reactions = True
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)


@bot.event
async def on_ready():
    print(f"Bot connecté : {bot.user}")


# COMMANDE QUI ENVOIE LES REGLES
@bot.command()
async def rules(ctx):

    await ctx.send(
"""Welcome to the Webew community.

To keep the server friendly, productive, and useful for everyone, please follow these rules.

Rules:

• be respectful to all members
• no harassment, hate speech, or discrimination
• no spam or excessive self-promotion
• keep discussions in the appropriate channels
• no illegal content or harmful activities
• listen to moderators and respect their decisions

Content guidelines:

• share useful knowledge and resources
• help other members when possible
• keep discussions constructive and positive
• avoid low-quality or irrelevant content

Failure to follow these rules may result in warnings, mutes, or bans.
"""
    )


# COMMANDE QUI ENVOIE LE MESSAGE DES ROLES
@bot.command()
async def roles(ctx):

    global MESSAGE_ID

    message = await ctx.send(
"""**Choose your role(s) by reacting below:**

💼 — Entrepreneur
💻 — Freelancer
🏢 — Agency Owner
🖥️ — UX/UI Designer
🎨 — Graphic Designer
✏️ — Logo Designer
🎬 — Motion Designer
📹 — Video Editor
📈 — SEO Specialist
🤖 — AI Builder
⚙️ — Bot Creator
🧩 — No-Code Builder
"""
    )

    MESSAGE_ID = message.id

    for emoji in EMOJI_ROLES:
        await message.add_reaction(emoji)


@bot.event
async def on_raw_reaction_add(payload):

    if payload.user_id == bot.user.id:
        return

    if payload.message_id != MESSAGE_ID:
        return

    emoji = str(payload.emoji)

    if emoji not in EMOJI_ROLES:
        return

    guild = bot.get_guild(payload.guild_id)
    member = guild.get_member(payload.user_id)

    role = guild.get_role(EMOJI_ROLES[emoji])

    if role:
        await member.add_roles(role)


@bot.event
async def on_raw_reaction_remove(payload):

    if payload.message_id != MESSAGE_ID:
        return

    emoji = str(payload.emoji)

    if emoji not in EMOJI_ROLES:
        return

    guild = bot.get_guild(payload.guild_id)
    member = guild.get_member(payload.user_id)

    role = guild.get_role(EMOJI_ROLES[emoji])

    if role:
        await member.remove_roles(role)


bot.run(TOKEN)