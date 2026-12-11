# ЛР4, п.2: echo-сервер, який працює постійно і обслуговує клієнтів по черзі
# Поки один клієнт підключений, інші чекають у черзі listen().
# Зупинка - Ctrl+C.

import socket
from datetime import datetime

HOST = "127.0.0.1"
PORT = 9090
BUF_SIZE = 1024


def handle_client(conn, number):
    """Обробляє одного клієнта: повертає йому всі отримані дані."""
    total = 0
    with conn:
        while True:
            chunk = conn.recv(BUF_SIZE)
            if not chunk:
                break
            total += len(chunk)
            print(f"   #{number} <- {chunk.decode('utf-8', 'replace')}")
            conn.sendall(chunk)
    print(f"   #{number} відключився, всього {total} байт")


def main():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((HOST, PORT))
    server.listen(5)              # до 5 клієнтів можуть чекати у черзі
    print(f"[server] працює на {HOST}:{PORT}, Ctrl+C - зупинити")

    served = 0
    try:
        while True:
            conn, addr = server.accept()
            served += 1
            time = datetime.now().strftime("%H:%M:%S")
            print(f"[{time}] клієнт #{served} з {addr[0]}:{addr[1]}")
            handle_client(conn, served)
    except KeyboardInterrupt:
        print(f"\n[server] зупинено, обслуговано клієнтів: {served}")
    finally:
        server.close()


if __name__ == "__main__":
    main()
