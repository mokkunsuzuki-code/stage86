# -*- coding: utf-8 -*-
"""
Stage86: 量子鍵 + MAC 付き安全送信（Alice側）
"""
import socket
from crypto_utils import load_key_auto, derive_keys, make_packet

HOST = "127.0.0.1"
PORT = 5656

def main():
    master = load_key_auto()
    enc_key, mac_key = derive_keys(master)

    # 送りたいメッセージ（ここを自由に変えてOK）
    message = "Stage86: QKD key + HMAC で完全性も保証されたメッセージです。"
    plaintext = message.encode("utf-8")

    packet = make_packet(plaintext, enc_key, mac_key)

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((HOST, PORT))
        s.sendall(packet)
        print("✅ 暗号化 + MAC 付きで送信しました")
        print(f"📩 元のメッセージ: {message}")

if __name__ == "__main__":
    main()
