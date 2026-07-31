# 🗨️ P2P Group Chat — Your First Network App!

A whole group of computers talking to each other. No website in the cloud —
just your own program passing messages across the network. Cool, right?

---

## 🧠 The Big Idea

One computer is the **meeting room** (the HOST). Everyone else **joins the
room** (the GUESTS). When anyone sends a message, the host passes it along to
everyone else — so the whole group sees it.

```
                        HOST  (the meeting room)
                     +------------------------+
                     |   python3 chat.py      |
                     |   choose  1            |
                     |   "Connect to me at    |
                     |     192.168.1.5"       |
                     +-----------+------------+
                          ^      ^      ^
                   Wi-Fi  |      |      |  Wi-Fi
              +-----------+   +--+---+   +-----------+
              |               |      |               |
     +--------+-------+  +----+------+--+   +--------+-------+
     |  GUEST: Bob    |  |  GUEST: Cara  |  |  GUEST: Dan    |
     |  choose 2      |  |  choose 2     |  |  choose 2      |
     |  type the IP   |  |  type the IP  |  |  type the IP   |
     +----------------+  +---------------+  +----------------+

   Bob sends "hi!"  ->  HOST  ->  everyone sees   <Bob>: hi!
```

- The **HOST** picks option **1** and waits. It shows its **IP address**
  (think of it like a home address for a computer on your network).
- Each **GUEST** picks option **2** and types the host's IP address to join.
- As soon as someone joins, everyone sees **✦ Bob joined the chat ✦**.
- Every message shows who sent it, like **`<Bob>: hi everyone!`** — including
  your own messages, which appear with **your** name in front. ✨

> 💡 There's no "Accept? (y/n)" step anymore. In a group chat, people join
> freely and everyone is simply told **who joined** — just like a real chat app.

---

## ▶️ How to Run It

You need **computers on the same Wi-Fi** (or you can test by yourself on one
computer by opening several terminals and connecting to `127.0.0.1`).

**On every computer**, open a terminal in this folder and type:

```bash
python3 chat.py
```

**The host (only one person):**
1. Type your name.
2. Choose **`1`** (Wait for a connection).
3. Share the IP address it shows you (like `192.168.1.5`) with your friends.

**Everyone else (as many as you like):**
1. Type your name.
2. Choose **`2`** (Connect).
3. Type the host's IP address.
4. Start chatting! 🎉

To leave the chat, type **`/quit`**. If the **host** leaves, the room closes
for everyone.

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
| A friend joined but I don't see old messages | You only receive messages sent **after** you join | That's normal — say hi and keep chatting! |

> 💡 Both computers **must use the same `PORT` number**. It's set to `12345`
> in `chat.py`. (We avoided `5000` because Mac's AirPlay already uses it!)

---

## 📖 New Words You Just Learned

- **Network** — computers connected so they can share information.
- **IP address** — a computer's address on the network.
- **Port** — like a numbered door on a computer. Programs use different doors
  so messages don't get mixed up.
- **Host** — the computer that opens the room and passes messages along.
- **Guest / Client** — a computer that connects to the host to join the room.
- **Broadcast** — sending the same message out to everyone at once.
- **Socket** — the "phone line" your program uses to send and receive bytes.
- **Thread** — lets your program do two things at once (listen for messages
  *and* let you type). The host uses **one thread per guest** so it can talk
  to everybody at the same time!

---

## 🚀 Challenge Ideas (Make It Your Own!)

1. Add **colors** so each person's name is a different color.
2. Add a `/help` command that lists the commands.
3. Add a `/who` command that shows everyone currently in the room.
4. Play a guessing game over the chat — one player thinks of a number!

Have fun — you just built a real network program. 👏
