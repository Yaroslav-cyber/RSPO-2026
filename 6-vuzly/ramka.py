
"""Рамка повідомлення: як відділити одне повідомлення від наступного в потоці TCP.

Формат: 4 байти довжини (big-endian) + JSON у UTF-8.
"""

import json
import os
import socket
import struct

HOST = os.environ.get("BROKER_HOST", "127.0.0.1")


def nadislaty(sock, obj):
    """Надіслати довжину повідомлення та JSON."""
    dani = json.dumps(obj, ensure_ascii=False).encode()
    sock.sendall(struct.pack(">I", len(dani)) + dani)


def otrymaty_rivno(sock, kilkist):
    """Отримати рівно kilkist байтів із TCP-з'єднання."""
    dani = b""

    while len(dani) < kilkist:
        chastyna = sock.recv(kilkist - len(dani))

        if not chastyna:
            raise ConnectionError("з'єднання закрито посеред повідомлення")

        dani += chastyna

    return dani


def otrymaty(sock):
    """Отримати одне повне повідомлення: заголовок + JSON."""
    zagolovok = otrymaty_rivno(sock, 4)

    dovzhyna = struct.unpack(">I", zagolovok)[0]

    dani = otrymaty_rivno(sock, dovzhyna)

    return json.loads(dani.decode("utf-8"))


# --------------------------------------------------------- зручні обгортки

def pidkliuchytys(port, taimaut=None):
    sock = socket.create_connection((HOST, port), timeout=taimaut)
    sock.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
    return sock


def zapyt(sock, obj):
    """Надіслати запит і дочекатись відповіді — синхронно, як RPC."""
    nadislaty(sock, obj)
    return otrymaty(sock)
