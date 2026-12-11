# ЛР1, п. 4: робота з Telegram через бібліотеку telethon
#   а) список учасників чату/групи
#   б) відправка повідомлення контакту або в чат
#
# Перед запуском:
#   pip install telethon
#   на https://my.telegram.org -> API development tools отримати api_id та api_hash
#   і вписати їх нижче. При першому запуску telethon попросить номер телефону та код.

from telethon import TelegramClient

API_ID = 1234567                      # свій api_id
API_HASH = "put_your_api_hash_here"   # свій api_hash

# файл сесії, щоб не вводити код щоразу
client = TelegramClient("lab1_session", API_ID, API_HASH)


async def show_members(chat, limit=50):
    """Виводить учасників чату. chat - це @username, посилання або id.
    Для каналів список учасників доступний тільки адміністратору."""
    entity = await client.get_entity(chat)
    print(f"\nУчасники '{getattr(entity, 'title', chat)}':")

    count = 0
    async for user in client.iter_participants(entity, limit=limit):
        full_name = " ".join(p for p in (user.first_name, user.last_name) if p)
        username = f"@{user.username}" if user.username else "-"
        print(f"{user.id:<12} {username:<22} {full_name}")
        count += 1
    print(f"Всього показано: {count}")


async def send_text(target, text):
    """Відправляє повідомлення. target: @username, номер телефону, 'me' або чат."""
    msg = await client.send_message(target, text)
    print(f"Відправлено, id повідомлення: {msg.id}")


async def main():
    me = await client.get_me()
    print(f"Увійшли як {me.first_name} (@{me.username})")

    while True:
        print("\n1 - учасники чату\n2 - надіслати повідомлення\n0 - вихід")
        choice = input("> ").strip()

        if choice == "1":
            chat = input("Чат (@username або посилання): ").strip()
            await show_members(chat)
        elif choice == "2":
            target = input("Кому (@username / 'me' для Збереженого): ").strip()
            text = input("Текст: ")
            await send_text(target, text)
        elif choice == "0":
            break
        else:
            print("Немає такого пункту")


if __name__ == "__main__":
    with client:
        client.loop.run_until_complete(main())
