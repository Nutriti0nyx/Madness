import os
import discord
from discord.ext import commands
from dotenv import load_dotenv
import json

def getScene():
    with open("scene", "r") as f:
        return int(f.read().strip())

load_dotenv()                       # charge le token depuis le fichier .env
TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
intents.message_content = True      # nécessaire pour lire les messages
intents.members = True              # nécessaire pour détecter les nouveaux membres

bot = commands.Bot(command_prefix="master:", intents=intents)

@bot.event
async def on_ready():
    print(f"Connecté en tant que {bot.user}")

@bot.event
async def on_member_join(member):
    print("join")
    server = member.guild
    channel = discord.utils.get(server.text_channels, name=member.name)
    if channel is None:
        channel = await server.create_text_channel(f"{member.name}", overwrites={server.default_role: discord.PermissionOverwrite(view_channel=False), member: discord.PermissionOverwrite(view_channel=True)})
        welcomeBack = discord.Embed(
                    title="Nouvelle âme ?",
                    description="Attends voir que le maître du jeu vienne t'accueillir.",
                    color=discord.Color.from_rgb(182, 127, 95),
                )
    else:
        await channel.set_permissions(member, view_channel=True)
        welcomeBack = discord.Embed(
            title="Mais qui avons-nous là ?",
            description="Ton retour nous enchante. Tu connais la chanson, je suppose.",
            color=discord.Color.from_rgb(182, 127, 95),
        )
        await channel.send(embed=welcomeBack)

@bot.command()
async def connect(ctx, user: discord.Member = None):
    if ctx.author.guild_permissions.administrator:
        if user is None:
            if ctx.message.reference:
                user = (await ctx.channel.fetch_message(ctx.message.reference.message_id)).author
            else:
                await ctx.send("Dis moi qui, peut-être ?")
                return
        server = ctx.guild
        try:
            channel = discord.utils.get(server.text_channels, name=user.name)
            await channel.set_permissions(user, view_channel=False)
            await ctx.send("Puisse le sort lui être favorable...")
            await ctx.guild.get_channel(getScene()).set_permissions(user, view_channel=True, send_messages=True)
        except:
            await ctx.send("Il a changé de nom, ce con !")
    else:
        await ctx.send("T'as tenté quoi sale fou ?")


@bot.command()
async def disconnect(ctx, *, user = None):
    if not user == "all":
        user = await commands.MemberConverter().convert(ctx, user)
    if ctx.author.guild_permissions.administrator:
        if user in (None,"all"):
            if ctx.message.reference:
                user = (await ctx.channel.fetch_message(ctx.message.reference.message_id)).author
            else:
                if user == "all":
                    for member in ctx.channel.members:
                        try:
                            channel = discord.utils.get(server.text_channels, name=member.name)
                            await channel.set_permissions(member, view_channel=True)
                            await ctx.send("Puisse le sort lui être favorable...")
                            await ctx.guild.get_channel(getScene()).set_permissions(member, view_channel=False, send_messages=True)
                        except:
                            print("Pas de salon attitré pour " + member.name)
                    await ctx.send("Rideau !")
                else:
                    await ctx.send("Dis moi qui, peut-être ?")
                return
        server = ctx.guild
        try:
            channel = discord.utils.get(server.text_channels, name=user.name)
            await channel.set_permissions(user, view_channel=True)
            await ctx.send("Puisse le sort lui être favorable...")
            await ctx.guild.get_channel(getScene()).set_permissions(user, view_channel=False, send_messages=True)
        except:
            await ctx.send("Il a changé de nom, ce con !")
    else:
        await ctx.send("T'as tenté quoi sale fou ?")

@bot.command()
async def awake(ctx, *, user: discord.Member = None):
    if ctx.author.guild_permissions.administrator:
        if user is None:
            if ctx.message.reference:
                user = (await ctx.channel.fetch_message(ctx.message.reference.message_id)).author
            else:
                await ctx.send("Dis moi qui, peut-être ?")
                return
        server = ctx.guild
        await ctx.send("Juste un coup d'oeil...")
        await ctx.guild.get_channel(getScene()).set_permissions(user, view_channel=True, send_messages=False)
    else:
        await ctx.send("T'as tenté quoi sale fou ?")

@bot.command()
async def blind(ctx, *, user: discord.Member = None):
    if ctx.author.guild_permissions.administrator:
        if user is None:
            if ctx.message.reference:
                user = (await ctx.channel.fetch_message(ctx.message.reference.message_id)).author
            else:
                await ctx.send("Dis moi qui, peut-être ?")
                return
        server = ctx.guild
        await ctx.send("Il est en assez.")
        await ctx.guild.get_channel(getScene()).set_permissions(user, view_channel=False, send_messages=True)
    else:
        await ctx.send("T'as tenté quoi sale fou ?")

@bot.command()
async def scene(ctx, *, channel: discord.TextChannel):
    if ctx.author.guild_permissions.administrator:
        with open("scene","w") as f:
            f.write(str(channel.id))
        await ctx.send("Changé !")
    else:
        await ctx.send("T'as tenté quoi sale fou ?")



@bot.command()
async def ping(ctx):
    await ctx.send("Pong !")

@bot.command()
async def dis(ctx, *, texte):
    await ctx.send(texte)

bot.run(TOKEN)