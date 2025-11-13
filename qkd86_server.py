# -*- coding: utf-8 -*-
"""
Stage86: 量子鍵 + MAC 付き安全受信（Bob側）
"""
import socket
from pathlib import Path
from crypto_utils import load_key_auto, derive_keys, open_packet

HOST = "127.0.0.1"
PORT = 5656

def main():
    master = load_key_auto()
    enc_key, mac_key = derive_keys(master)

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((HOST, PORT))
        s.listen(1)
        print(f"[Bob] Listening on {HOST}:{PORT} ...")
        conn, addr = s.accept()
        with conn:
            print(f"[Bob] Connected by {addr}")
            data = conn.recv(4096)
            if not data:
                print("[Bob] No data received.")
                return
            plaintext, ok = open_packet(data, enc_key, mac_key)
            if not ok:
                print("❌ MAC 検証失敗：メッセージが改ざんされた可能性があります")
                return

            # 正常ならファイルに保存
            Path("stage86_received.txt").write_bytes(plaintext)
            print("✅ 安全に受信・復号完了 → stage86_received.txt に保存")
            try:
                print(f"📩 内容: {plaintext.decode('utf-8')}")
            except UnicodeDecodeError:
                print("📩 内容: （バイナリデータのため表示不可）")

if __name__ == "__main__":
    main()
