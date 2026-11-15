#?---------------------------[MODULES]-------------------------------

import os
import discord
from discord.ext import commands
from dotenv import load_dotenv
import json

#?---------------------------[EMBED]-------------------------------
#* First join
welcome = discord.Embed(title="Nouvelle âme ?",
                      description="Bienvenue à toi, très jeune pousse. Patience, nous allons bientôt nous occuper de ton cas.",
                      colour=0xf50000)

welcome.set_author(name="Who are you ?",
                   url="http://www.republiquedesmangues.fr/")

welcome.set_image(url="https://media.discordapp.net/attachments/1571438749362036806/1571439029109653525/b379bf08ecb6a7e289478a765fbaa79f.png?ex=6afabc24&is=6af96aa4&hm=a4da90ecb6312f70ba1ca09060a796e19fd2796d465795fa265ab27dfa678e41&format=webp&quality=lossless")

welcome.set_thumbnail(url="https://media.discordapp.net/attachments/1571438749362036806/1571438844795158659/image.png?ex=6afabbf8&is=6af96a78&hm=e4206cd081faf090768cf8b105361cafca9040a9421f9c860bacb892ec9b1672&format=webp&quality=lossless")

welcome.set_footer(text="I'm not mad ! I'm not mad !",
                   icon_url="https://media.discordapp.net/attachments/1571438749362036806/1571441838693290024/image.png?ex=6afabec2&is=6af96d42&hm=ac73d96f39c1d6e6974248c72adb9b710d1ec941f212ce9bbb8d93760c4707ce&format=webp&quality=lossless")


#* Join
welcomeBack = discord.Embed(title="Mais qui avons-nous là ?",
                           description="Ton retour nous enchante. Tu connais la chanson, je suppose.",
                           colour=0xf50000)

welcomeBack.set_author(name="I do know you !",
                       url="http://www.republiquedesmangues.fr/")

welcomeBack.set_image(url="https://media.discordapp.net/attachments/1571438749362036806/1571439846143299624/55f8cae2c07802bf0063afe33bd422a2.png?ex=6afabce7&is=6af96b67&hm=1d312c54b6609ceb69828aa19a8a17461fde444ebe6dfda34c3756036ed02128&format=webp&quality=lossless&width=384&height=384")

welcomeBack.set_thumbnail(url="https://media.discordapp.net/attachments/1571438749362036806/1571439268516335748/ac93d269c96a21737ce313555dcb079f.png?ex=6afabc5d&is=6af96add&hm=c0371493e1932bd37926f517ebe489320ab417aafa83e8ba80cd16bac4e7c6ca&format=webp&quality=lossless")

welcomeBack.set_footer(text="I'm not mad ! I'm not mad !",
                       icon_url="https://media.discordapp.net/attachments/1571438749362036806/1571441838693290024/image.png?ex=6afabec2&is=6af96d42&hm=ac73d96f39c1d6e6974248c72adb9b710d1ec941f212ce9bbb8d93760c4707ce&format=webp&quality=lossless")


#?---------------------------[FUNCTIONS]-------------------------------

def getScene():
    with open("scene", "r") as f:
        return int(f.read().strip())

load_dotenv()                       # charge le token depuis le fichier .env
TOKEN = os.getenv("DISCORD_TOKEN")

async def log(ctx, command, type, user, channel):
    log_channel = ctx.guild.get_channel(1571479290808369182)
    if not log_channel:
        print("Log channel not found.")
        return
    if type == "u":
        await log_channel.send(f"{command}: affected on {user.name}")
        print(f"{command}: affected on {user.name}")
        return
    
    if type == "c":
        await log_channel.send(f"{command}: affected in {channel.name}")
        print(f"{command}: affected in {channel.name}")
        return

    if type == "cu":
        await log_channel.send(f"{command}: affected on {user.name} in {channel.name}")
        print(f"{command}: affected on {user.name} in {channel.name}")
        return
    
    if type == "!u":
        await log_channel.send(f"{command}: failed on {user.name}")
        print(f"{command}: failed on {user.name}")
        return
    
    if type == "!c":
        await log_channel.send(f"{command}: failed in {channel.name}")
        print(f"{command}: failed in {channel.name}")
        return

    if type == "!cu":
        await log_channel.send(f"{command}: failed on {user.name} in {channel.name}")
        print(f"{command}: failed on {user.name} in {channel.name}")
        return

#?---------------------------[BOT]-------------------------------

intents = discord.Intents.default()
intents.message_content = True      # nécessaire pour lire les messages
intents.members = True              # nécessaire pour détecter les nouveaux membres

bot = commands.Bot(command_prefix="master:", intents=intents)

#?---------------------------[AUTOMATION]-------------------------------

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
        global welcome #*Ref : l11
        await channel.send(embed=welcome)
        await log(member, "welcome", "u", member, channel)
    else:
        await channel.set_permissions(member, view_channel=True)
        global welcomeBack #*Ref : l27
        await channel.send(embed=welcomeBack)
        await log(member, "welcome", "u", member, channel)

#?---------------------------[COMMANDS]-------------------------------
#* Start RP
@bot.command()
async def connect(ctx, user: discord.Member = None):
    if ctx.author.guild_permissions.administrator:
        if user is None:
            if ctx.message.reference:
                user = (await ctx.channel.fetch_message(ctx.message.reference.message_id)).author
                await log(ctx, "connect", "u", user, None)
            else:
                await ctx.send("Dis moi qui, peut-être ?")
                await log(ctx, "connect", "!u", user, None)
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

#* End RP
@bot.command()
async def disconnect(ctx, *, user = None):
    if not user in ("all", None):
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
                            await ctx.guild.get_channel(getScene()).set_permissions(member, view_channel=False, send_messages=True)
                            await log(ctx, "disconnect", "u", user, None)
                        except:
                            print("Pas de salon attitré pour " + member.name)
                            await log(ctx, "disconnect", "!u", user, None)
                    await ctx.send("Rideau !")
                else:
                    await ctx.send("Dis moi qui, peut-être ?")
                return
        server = ctx.guild
        try:
            channel = discord.utils.get(server.text_channels, name=user.name)
            await channel.set_permissions(user, view_channel=True)
            await ctx.send(f"C'est la fin du voyage pour {user.name}...")
            await ctx.guild.get_channel(getScene()).set_permissions(user, view_channel=False, send_messages=True)
            await log(ctx, "disconnect", "u", user, None)
        except:
            await ctx.send("Il a changé de nom, ce con !")
            await log(ctx, "disconnect", "!u", user, None)
    else:
        await ctx.send("T'as tenté quoi sale fou ?")

#* Spectate
@bot.command()
async def awake(ctx, *, user: discord.Member = None):
    if ctx.author.guild_permissions.administrator:
        if user is None:
            if ctx.message.reference:
                user = (await ctx.channel.fetch_message(ctx.message.reference.message_id)).author
            else:
                await log(ctx, "awake", "!u", user, None)
                await ctx.send("Dis moi qui, peut-être ?")
                return
        server = ctx.guild
        await ctx.send("Juste un coup d'oeil...")
        await ctx.guild.get_channel(getScene()).set_permissions(user, view_channel=True, send_messages=False)
        await log(ctx, "awake", "u", user, None)
    else:
        await ctx.send("T'as tenté quoi sale fou ?")

#* End Spectate
@bot.command()
async def blind(ctx, *, user: discord.Member = None):
    if ctx.author.guild_permissions.administrator:
        if user is None:
            if ctx.message.reference:
                user = (await ctx.channel.fetch_message(ctx.message.reference.message_id)).author
            else:
                await log(ctx, "blind", "!u", user, None)
                await ctx.send("Dis moi qui, peut-être ?")
                return
        server = ctx.guild
        await ctx.send("Il est en assez.")
        await ctx.guild.get_channel(getScene()).set_permissions(user, view_channel=False, send_messages=True)
        await log(ctx, "blind", "u", user, None)
    else:
        await ctx.send("T'as tenté quoi sale fou ?")

#* Change scene
@bot.command()
async def freeze(ctx):
    for member in ctx.channel.members:
        scene = ctx.guild.get_channel(getScene())
        await scene.set_permissions(member, view_channel=scene.overwrites_for(member).view_channel, send_messages=False)
        await log(ctx, "freeze", "uc", member, scene)
    await ctx.guild.get_channel(getScene()).send("# PAUSE !")


#* Change scene
@bot.command()
async def scene(ctx, *, channel: discord.TextChannel):
    if ctx.author.guild_permissions.administrator:
        with open("scene","w") as f:
            f.write(str(channel.id))
        await ctx.send("Changé !")
    else:
        await ctx.send("T'as tenté quoi sale fou ?")


#?---------------------------[BOT RUN]-------------------------------
bot.run(TOKEN)