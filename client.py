import os
import discord
import random
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv('DISCORD_TOKEN')
GUILD = os.getenv('DISCORD_GUILD')

client = discord.Client(intents=discord.Intents.all())

@client.event
async def on_ready():
    guild = discord.utils.get(client.guilds, name=GUILD)
   
    print(
        f'{client.user} is connected to the following guild:\n'
        f'{guild.name}(id: {guild.id})'
        )
    
    # members = '\n - '.join([member.name for member in guild.members])
    # print(f'Guild Members:\n - {members}')

@client.event
async def on_member_join(member):
    await member.create_dm()
    await member.dm_channel.send(f'Hi {member.name}, welcome to my Discord server!')

@client.event
async def on_message(message):
    if message.author == client.user:
        return
    quotes = [
        'I\'m the human form of the 100 emoji.', 
        'Bingpot!', 
        (
            'Cool. Cool cool cool, '
            'no doubt no doubt'
        ),
    ]
    if message.content == '99!':
        response = random.choice(quotes)
        await message.channel.send(response)
        print('responded')

client.run(TOKEN)