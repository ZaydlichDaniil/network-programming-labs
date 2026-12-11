# ЛР4, п.1a: echo-клієнт
# Запуск:  python echo_client.py "будь-який текст"
#     або  python echo_client.py      (тоді текст запитується з клавіатури)

import socket
import sys

HOST = "127.0.0.1"
PORT = 9090
BUF_SIZE = 1024


def send_and_receive(text):
    raw_bytes = text.encode("utf-8")

    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.settimeout(5)          # не чекати вічно, якщо сервер мовчить
    try:
        client.connect((HOST, PORT))
        client.sendall(raw_bytes)

        # читаємо, доки не отримаємо стільки ж байт, скільки відправили
        received = b""
        while len(received) < len(raw_bytes):
            chunk = client.recv(BUF_SIZE)
            if not chunk:
                break
            received += chunk
    finally:
        client.close()

    return received.decode("utf-8")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        user_text = " ".join(sys.argv[1:])
    else:
        user_text = input("Повідомлення для сервера: ")

    try:
        reply = send_and_receive(user_text)
    except ConnectionRefusedError:
        print("Сервер не запущений")
    else:
        print(f"Відправлено: {user_text}")
        print(f"Отримано:    {reply}")
        print("Збігається" if reply == user_text else "НЕ збігається")
