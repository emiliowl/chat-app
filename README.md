# 🗨️ P2P Chat — Your First Network App!

Two computers talking directly to each other. No website, no server in the
middle — just your program sending messages across the network. Cool, right?

---

## 🧠 The Big Idea

When two computers talk, one has to **open a door** and the other has to
**knock on it**. That's the whole trick!

```
        HOST (opens the door)                 GUEST (knocks on the door)
     +------------------------+            +------------------------+
     |                        |            |                        |
     |   python3 chat.py      |            |   python3 chat.py      |
     |   choose  1            |            |   choose  2            |
     |                        |            |                        |
     |   "Waiting on          |            |   "Type partner's IP"  |
     |    192.168.1.5"  <-----|------------|-- types 192.168.1.5    |
     |                        |   Wi-Fi    |                        |
     |   "Accept? (y/n)"      |            |                        |
     |   types  y     --------|----------->|   "You're in!"         |
     |                        |            |                        |
     |   💬  <=== messages go both ways ===> 💬                     |
     +------------------------+            +------------------------+
```

- The **HOST** picks option **1** and waits. It shows its **IP address**
  (think of it like a home address for a computer on your network).
- The **GUEST** picks option **2**, types the host's IP address, and knocks.
- The host says **yes**, and the chat begins! Messages fly both ways. ✨

---

## ▶️ How to Run It

You need **two computers on the same Wi-Fi** (or the same computer twice,
using `127.0.0.1`, to test by yourself).

**On both computers**, open a terminal in this folder and type:

```bash
python3 chat.py
```

**Player 1 (the host):**
1. Type your name.
2. Choose **`1`** (Wait for a connection).
3. Write down the IP address it shows you (like `192.168.1.5`).
4. Wait. When your friend knocks, type **`y`** to let them in.

**Player 2 (the guest):**
1. Type your name.
2. Choose **`2`** (Connect).
3. Type your friend's IP address.
4. Start chatting! 🎉

To leave the chat, type **`/quit`**.

---

## 🕵️ Finding Your IP Address

The host's screen shows it for you automatically. But if you're curious how
to find it yourself:

- **Mac:** System Settings → Wi-Fi → Details → look for **IP Address**.
- **Windows:** open Command Prompt and type `ipconfig`, then look for
  **IPv4 Address**.

An IP address on your home network usually looks like `192.168.x.x`.

---

## 🛠️ If It Doesn't Work (Don't Panic!)

| Problem | Likely reason | Fix |
|---|---|---|
| "Could not reach that address" | Wrong IP, or not on the same Wi-Fi | Double-check the IP; make sure **both** computers use the **same** Wi-Fi |
| "Address already in use" | The door number is busy | Change `PORT` at the top of `chat.py` to another number (like `12346`) on **both** computers |
| Firewall pops up asking to allow Python | Your computer is being careful | Click **Allow** |
| Nothing happens when guest connects | The host hasn't typed `y` yet | On the host, type `y` and press Enter |

> 💡 Both computers **must use the same `PORT` number**. It's set to `12345`
> in `chat.py`. (We avoided `5000` because Mac's AirPlay already uses it!)

---

## 📖 New Words You Just Learned

- **Network** — computers connected so they can share information.
- **IP address** — a computer's address on the network.
- **Port** — like a numbered door on a computer. Programs use different doors
  so messages don't get mixed up.
- **Host** — the computer that waits and opens the door.
- **Guest / Client** — the computer that connects to the host.
- **Peer-to-peer (P2P)** — two computers talking *directly*, as equals, with
  no boss in the middle.
- **Socket** — the "phone line" your program uses to send and receive bytes.
- **Thread** — lets your program do two things at once (listen for messages
  *and* let you type).

---

## 🚀 Challenge Ideas (Make It Your Own!)

1. Put `You:` in front of your own messages so it reads like a real chat app.
2. Add **colors** to the names using terminal color codes.
3. Add a `/help` command that lists the commands.
4. Play a guessing game over the chat — one player thinks of a number!

Have fun — you just built a real network program. 👏
