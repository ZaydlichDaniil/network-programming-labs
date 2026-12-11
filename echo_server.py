# ЛР4, п.1: echo-сервер на socket API
# Приймає ОДНЕ з'єднання, повертає клієнту все, що отримав, і завершується.

import socket

HOST = "127.0.0.1"
PORT = 9090
BUF_SIZE = 1024

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)   # IPv4 + TCP
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)  # щоб порт звільнявся одразу
server.bind((HOST, PORT))
server.listen(1)
print(f"[server] чекаю на клієнта {HOST}:{PORT}")

conn, addr = server.accept()
print(f"[server] підключився {addr[0]}:{addr[1]}")

while True:
    chunk = conn.recv(BUF_SIZE)
    if not chunk:                 # порожні байти = клієнт закрив з'єднання
        break
    print(f"[server] отримано {len(chunk)} байт: {chunk.decode('utf-8', 'replace')}")
    conn.sendall(chunk)           # echo - відсилаємо те саме назад

conn.close()
server.close()
print("[server] роботу завершено")
