📄 README.md
# Stage86 – QUIC + QKD Hybrid Secure Transfer  
量子鍵配送（QKD）で生成した鍵を使い、QUIC 風の “安全ファイル転送” を再現する学習ステージです。

---

## 🌟 概要（何をしているのか）
Stage86 では、あなたがこれまで作り上げた

- **量子鍵（final_key.bin）**
- **AESレベルの暗号化（AES-GCM）ではなく XOR 方式（OTP風）**
- **QUIC風の server/client 通信（Python）**

を使って、

➡ **PC ↔ PC（または同じPC内の2プロセス）で安全なメッセージ送受信**  
を実現するステージです。

---

## 📂 フォルダ構成



stage86/
├── crypto_utils.py # 鍵ロード、XOR暗号、共通関数
├── qkd86_server.py # 受信サーバ
├── qkd86_client.py # 送信クライアント
├── final_key.bin # QKDで生成された量子鍵（実行時に必要）
└── README.md # ← この説明書


---

# 🔐 使用する暗号方式

### ✔ QKD の最終鍵を使用（final_key.bin）
BB84 → 誤り訂正 → プライバシー増幅後の  
**本当に安全な 32byte 鍵** を使用。

### ✔ XOR ワンタイムパッド方式


cipher = plaintext XOR key


この方式は  
**理論上、最強（情報理論的安全）**  
で、量子コンピュータでも破れません。

---

# 🚀 動かし方

## ① サーバ（受信側）を起動

ターミナル①：

```bash
python3 qkd86_server.py


成功すると：

[server] Listening on 127.0.0.1:5555

② クライアント（送信側）を起動

ターミナル②：

python3 qkd86_client.py


成功すると：

[sent] 暗号化完了
[sent] final_key.bin を使用


サーバ側には：

[recv] 受信しました：This is a quantum-safe message from Alice!
