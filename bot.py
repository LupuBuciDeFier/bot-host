import os
from telethon import TelegramClient, events
from telethon.sessions import StringSession

API_ID = int(os.environ["TG_API_ID"])
API_HASH = os.environ["TG_API_HASH"]
SESSION_STRING = os.environ["TG_SESSION_STRING"]
OWNER_ID = int(os.environ["TG_OWNER_ID"])  # ID-ul tău numeric de Telegram

client = TelegramClient(StringSession(SESSION_STRING), API_ID, API_HASH)


@client.on(events.NewMessage(pattern=r"^/menu(?:\s|$)"))
async def menu_handler(event):
    # Ignoră orice alt user, chiar și în grupuri sau DM-uri
    if event.sender_id != OWNER_ID:
        return

    await event.reply("salut")


async def main():
    await client.start()
    print("Botul (userbot) este pornit.")
    await client.run_until_disconnected()


if __name__ == "__main__":
    client.loop.run_until_complete(main())
