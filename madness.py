#?---------------------------[MODULES]-------------------------------

import os
import discord
import re
from discord.ext import commands
from dotenv import load_dotenv

#?---------------------------[GLOBAL]-------------------------------

CATEGORIES = {"FORGOTTEN" : 1580239977869086832,
"FERN" : 1578392038028742727,
"INVITED" : 1578391769723305984,
"FOOLS" : 1578391241068908605,
"CURIOUS" : 1578390882946785310
}

VIDEO = {
    "0004102": "https://youtu.be/HWIirFVriAU",  # Abigael
    "0002102": "https://youtu.be/QcuAGKQduXE",  # Vivian
    "0003102": "https://youtu.be/MmimNY8dv8Y",  # Machine
    "0007102": "https://youtu.be/-gQzci5YW0o",  # Chen
    "0008102": "https://youtu.be/KzJb8m4WaCc",  # Bri
    "0009101": "https://youtu.be/AZ9ZB2K-Low",  # Az
    "0005102": "https://youtu.be/_eUzMYEPZsU",  # Ambre
    "B[!]":"https://youtu.be/-2neOyoq6y4"
}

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


#* Leave
goodbye = discord.Embed(title="Quelqu'un est parti.",
                        description="Voilà quelqu'un qui ne se réveillera jamais...",
                        colour=0xf50000)

#* Connect
connection = discord.Embed(title="Affectation du patient...",
                           description="Puisse le sort lui être favorable...",
                           colour=0xf50000)
connection.set_image(url="https://media.discordapp.net/attachments/1571438749362036806/1571817365556166727/3e4e04e1cc89af1cf02ccbf135576401.png?ex=6afc1c7e&is=6afacafe&hm=c79a53c38216527b301400a0443bb0e36199fdfb65a349d957f48c731a70e4d3&format=webp&quality=lossless")


#* Disconnect
disconnection = discord.Embed(title="Désaffectation du patient...",
                           description="C'est la fin du voyage pour lui...",
                           colour=0xf50000)
disconnection.set_image(url="https://media.discordapp.net/attachments/1571438749362036806/1571825440673370162/c255a347f877b6e5a4d8715a3daf4f2d.png?ex=6afc2404&is=6afad284&hm=bcd1c1e3fa424c72baf8c7298ce8baed1a904112b39dc2f60be5ffcee262ad44&format=webp&quality=lossless")


#* Disconnect all
adisconnection = discord.Embed(title="Désaffectation de tous les patients...",
                           description="Rideau !",
                           colour=0xf50000)
adisconnection.set_image(url="https://media.discordapp.net/attachments/1571438749362036806/1571825019921629234/FromKlickpin.com-Stylethesecreativenurserydecortipsthatbringstylefunctionandpersonalitytogetherwithaesthetictouchesthatphotogra-ezgif.com-video-to-gif-converter.gif?ex=6afc239f&is=6afad21f&hm=8ccd83d8e3f325cffff5fde001c74c8fbe7ac0bbab94fe6427596ca6d7b40dd5")


#* Awake
spectate = discord.Embed(title="Omniscience activée",
                           description="Juste un coup d'œil...",
                           colour=0xf50000)
spectate.set_image(url="https://media.discordapp.net/attachments/1571438749362036806/1571825794513244250/1c58c956dbc6f88ce9d99b339c187556.png?ex=6afc2458&is=6afad2d8&hm=1e3eada11bfb9def3f86fbb5f1fab3a8eff3b5709078d447e50cf2c78cf040c6&format=webp&quality=lossless")


#* Blind
unspectate = discord.Embed(title="Omniscience retirée",
                           description="Il est est assez.",
                           colour=0xf50000)
unspectate.set_image(url="https://media.discordapp.net/attachments/1571438749362036806/1571831481968492594/57bc0cc40f920330327b538e1b7d2ac7.png?ex=6afc29a4&is=6afad824&hm=64e77a3b221e3872a5225865f5dd1a2fd94893e6e6109a887a0cb86087462e69&format=webp&quality=lossless")

#* Freeze
pause = discord.Embed(description="# PAUSE !",
                           colour=0xf50000)

#* Resume
resume = discord.Embed(description="# ON REPREND !",
                           colour=0xf50000)

#* Free
oneUseEmbed = discord.Embed(title="C'était pas scripté, ça...",
                           description="Si vous voyez ce salon, c'est que le bot a rencontré un souci. On vous invite à mentionner <@705370814647763004> pour régler ça.",
                           colour=0xf50000)
oneUseEmbed.set_image(url="https://media.discordapp.net/attachments/1571438749362036806/1571857024793452594/6dfc585cedead54265ccc4f1febcc18a.png?ex=6afc416e&is=6afaefee&hm=93c8ca11b59b353f2082a6cc12fdf129d50651f346e8d9943c7b42b7527bf93c&format=webp&quality=lossless")


#?---------------------------[FUNCTIONS]-------------------------------

def sanitize(username):
    sanitized = ""
    for char in username:
        if not char in ".":
            sanitized+=char
    return sanitized

def getScene():
    with open("scene", "r") as f:
        return int(f.read().strip())

async def log(ctx, command, type, user = None, channel = None):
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

load_dotenv()                       # charge le token depuis le fichier .env
TOKEN = os.getenv("DISCORD_TOKEN")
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
    server = member.guild
    channel = discord.utils.get(server.text_channels, name=sanitize(member.name))
    await member.guild.get_channel(1571853905552474192).set_permissions(member, view_channel=False)
    if channel is None:
        channel = await server.create_text_channel(sanitize(member.name), overwrites={server.default_role: discord.PermissionOverwrite(view_channel=False), member: discord.PermissionOverwrite(view_channel=True)})
        global welcome #*Ref : l10
        await channel.send(embed=welcome)
        await channel.send("<@705370814647763004>")
        await log(member, "welcome", "u", member, channel)
    else:
        await channel.set_permissions(member, view_channel=True)
        global welcomeBack #*Ref : l26
        await channel.send(embed=welcomeBack)
        await channel.send("<@705370814647763004>")
        await log(member, "welcome", "u", member, channel)


@bot.event
async def on_member_remove(member):
    server = member.guild
    channel = discord.utils.get(server.text_channels, name=sanitize(member.name))
    if channel is None:
        await log(member, "unknown leave", "u", member, channel)
    else:
        global goodbye #*Ref : l44
        await channel.send("<@705370814647763004>")
        await channel.send(embed=goodbye)
        await log(member, "leave", "u", member, channel)
        category = await bot.fetch_channel(CATEGORIES["FORGOTTEN"])   
        await channel.edit(category=category)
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
        channel = discord.utils.get(server.text_channels, name=sanitize(user.name))
        await channel.set_permissions(user, view_channel=False)
        await ctx.send(embed=connection) #*Ref : l49
        await ctx.guild.get_channel(getScene()).set_permissions(user, view_channel=True, send_messages=True)
    else:
        await ctx.send("T'as tenté quoi sale fou ?")

#* End RP
@bot.command()
async def disconnect(ctx, *, user = None):
    if not user in ("all", None):
        user = await commands.MemberConverter().convert(ctx, user)
    if ctx.author.guild_permissions.administrator:
        server = ctx.guild
        if user in (None,"all"):
            if ctx.message.reference:
                user = (await ctx.channel.fetch_message(ctx.message.reference.message_id)).author
            else:
                if user == "all":
                    for member in ctx.channel.members:
                        channel = discord.utils.get(server.text_channels, name=sanitize(member.name))
                        if channel is None:
                            await log(ctx, "disconnect", "!u", member, None)
                        else:
                            await channel.set_permissions(member, view_channel=True)
                            await ctx.guild.get_channel(getScene()).set_permissions(member, view_channel=False, send_messages=True)
                            await log(ctx, "disconnect", "u", member, None)
                    await ctx.send(embed=adisconnection) #*Ref : l63
                else:
                    await ctx.send("Dis moi qui, peut-être ?")
                return
        channel = discord.utils.get(server.text_channels, name=sanitize(user.name))
        await channel.set_permissions(user, view_channel=True)
        await ctx.send(embed=disconnection) #*Ref : l56
        await ctx.guild.get_channel(getScene()).set_permissions(user, view_channel=False, send_messages=True)
        await log(ctx, "disconnect", "u", user, None)
    else:
        await ctx.send("T'as tenté quoi sale fou ?")

#* Change everyone
@bot.command()
async def next(ctx, *, user = None):
    if not user in ("all", None):
        user = await commands.MemberConverter().convert(ctx, user)
    if ctx.author.guild_permissions.administrator:
        if user in (None,"all"):
            if ctx.message.reference:
                user = (await ctx.channel.fetch_message(ctx.message.reference.message_id)).author
            else:
                if user == "all":
                    for member in ctx.channel.members:
                        if member.bot: continue
                        await ctx.channel.set_permissions(member, view_channel=False)
                        await ctx.guild.get_channel(getScene()).set_permissions(member, view_channel=True, send_messages=True)
                        await log(ctx, "next", "u", member, None)
                    await ctx.send("Tout le monde dégage !")
                else:
                    await ctx.send("Dis moi qui, peut-être ?")
                return
        await ctx.channel.set_permissions(user, view_channel=False)
        await ctx.guild.get_channel(getScene()).set_permissions(user, view_channel=True, send_messages=True)
        await ctx.send("You ! Out !")
        await log(ctx, "next", "u", user, None)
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
        await ctx.send(embed=spectate) #*Ref : l69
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
        await ctx.send(embed=unspectate) #*Ref : l76
        await ctx.guild.get_channel(getScene()).set_permissions(user, view_channel=False, send_messages=True)
        await log(ctx, "blind", "u", user, None)
    else:
        await ctx.send("T'as tenté quoi sale fou ?")

#* Pause
@bot.command()
async def freeze(ctx):
    for member in ctx.channel.members:
        scene = ctx.guild.get_channel(getScene())
        await scene.set_permissions(member, view_channel=scene.overwrites_for(member).view_channel, send_messages=False)
        await log(ctx, "freeze", "uc", member, scene)
    await ctx.guild.get_channel(getScene()).send(embed=pause) #*Ref : l82

#* Resume
@bot.command()
async def free(ctx):
    for member in ctx.channel.members:
        scene = ctx.guild.get_channel(getScene())
        await scene.set_permissions(member, view_channel=scene.overwrites_for(member).view_channel, send_messages=None)
        await log(ctx, "free", "uc", member, scene)
    await ctx.guild.get_channel(getScene()).send(embed=resume) #*Ref : l82


#* Role
@bot.command()
async def assign(ctx, *, args):
    if ctx.author.guild_permissions.administrator:
        id = re.search(r"<@!?(\d+)>",args)
        if id:
            user = ctx.guild.get_member(int(id.group(1)))
        else:
            if ctx.message.reference:
                user = (await ctx.channel.fetch_message(ctx.message.reference.message_id)).author
            else:
                await ctx.send("Dis moi qui, peut-être ?")
                return
        subject = " ".join(args.split(id.group(0))) if id else args
        if subject is None:
            await ctx.send("T'as pas donné de nom")
            return
        server = ctx.guild
        role = await server.create_role(name="En cours...", hoist=True)
        with open("count","r+") as f:
            count = int(f.read().strip())
            f.seek(0)
            f.write(str(count + 1))
            f.truncate()
        role = await role.edit(name=f"Patient #{(count + 1):04d} : {subject}")
        anchor = server.get_role(1572271796613554176)
        await role.move(above=anchor)
        await anchor.move(above=role)
        await user.add_roles(role)
        await ctx.send(f"{role.name} assigné")
        await log(ctx, "assign", "u", user, None)


#* Change scene
@bot.command()
async def scene(ctx, *, channel: discord.TextChannel):
    if ctx.author.guild_permissions.administrator:
        with open("scene","w") as f:
            f.write(str(channel.id))
        await ctx.send("Changé")
        await log(ctx, "scene", "c", None, channel)
    else:
        await ctx.send("T'as tenté quoi sale fou ?")

#* Access video
@bot.command()
async def access(ctx, *, number):
    if ctx.author.guild_permissions.administrator:
        code = number.split(" ")[-1]
        if code in VIDEO:
            await ctx.send(VIDEO[code])
        else:
            await ctx.send("Code inconnu.")
    else:
        await ctx.send("T'as tenté quoi sale fou ?")

#* Custom
@bot.command()
async def magic(ctx):
    if ctx.author.guild_permissions.administrator:
        await ctx.send(embed=oneUseEmbed) #*Ref : l91
        for member in ctx.channel.members:
            await ctx.channel.set_permissions(member, view_channel=False)
    else:
        await ctx.send("T'as tenté quoi sale fou ?")


#* Force join
@bot.command()
async def force(ctx, *, user: discord.Member = None):
    if ctx.author.guild_permissions.administrator:
        if user is None:
            if ctx.message.reference:
                user = (await ctx.channel.fetch_message(ctx.message.reference.message_id)).author
            else:
                await log(ctx, "awake", "!u", user, None)
                await ctx.send("Dis moi qui, peut-être ?")
                return
        server = ctx.guild
        channel = discord.utils.get(server.text_channels, name=sanitize(user.name))
        await user.guild.get_channel(1571853905552474192).set_permissions(user, view_channel=False)
        if channel is None:
            channel = await server.create_text_channel(sanitize(user.name), overwrites={server.default_role: discord.PermissionOverwrite(view_channel=False), user: discord.PermissionOverwrite(view_channel=True)})
            global welcome #*Ref : l10
            await channel.send(embed=welcome)
            await log(user, "welcome", "uc", user, channel) #! Doesn't
        else:
            await channel.set_permissions(user, view_channel=True)
            global welcomeBack #*Ref : l26
            await channel.send(embed=welcomeBack)
            await log(user, "welcome", "uc", user, channel)
    else:
        await ctx.send("T'as tenté quoi sale fou ?")

#* Change channel category
@bot.command()
async def set(ctx, *, type):
    if ctx.author.guild_permissions.administrator:
        category = await bot.fetch_channel(CATEGORIES[type])
        await ctx.channel.edit(category=category)
    else:
        await ctx.send("T'as tenté quoi sale fou ?")

#?---------------------------[BOT RUN]-------------------------------
bot.run(TOKEN) 


#!---------------------------[KNOWN ISSUES]-------------------------------
#! Force logs fail
#! All excepts fail