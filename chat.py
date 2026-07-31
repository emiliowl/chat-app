"""
chat.py  -  A tiny GROUP chat app  🗨️🗨️🗨️

This is your FIRST network program!
Many computers can talk to each other at the same time.

How it works (the big idea):
  - ONE player chooses "Wait for a connection" and becomes the HOST.
    The host is like the meeting room: everyone connects to it.
    The host tells you its IP address (like a home address for computers).
  - EVERY other player chooses "Connect" and types that IP address.
  - Now everyone is in the same room. When anyone sends a message,
    the host passes it along to everyone else. 🎉

  Your own messages show up with your name in front, like this:
      <Alice>: hello everyone!

We only use tools that come WITH Python, so nothing to install:
  - socket    -> lets computers send bytes to each other over the network
  - threading -> lets us listen and type AT THE SAME TIME
  - os        -> lets us clear the screen and turn on colors
"""

import socket
import threading
import subprocess
import os

# The "door number" everyone agrees to use. Any number 1024-65535 is fine.
# (We avoid 5000/7000 because Mac's AirPlay already uses those.)
PORT = 12345


# ----------------------------------------------------------------------------
#  Little helpers everyone uses
# ----------------------------------------------------------------------------

def clear_screen():
    """Wipe the terminal so the chat starts on a clean page."""
    # 'cls' on Windows, 'clear' on Mac/Linux.
    subprocess.run("cls" if os.name == "nt" else "clear", shell=True)


def enable_fancy_text():
    """Let older Windows terminals understand our screen tricks (harmless elsewhere)."""
    if os.name == "nt":
        try:
            import ctypes
            k = ctypes.windll.kernel32
            k.SetConsoleMode(k.GetStdHandle(-11), 7)
        except Exception:
            pass  # not a big deal if it doesn't work


def get_my_ip():
    """Find this computer's address on the local network.

    Trick: we pretend to reach out to the internet (we don't actually send
    anything). The computer then tells us which address it *would* use.
    """
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
    except Exception:
        ip = "127.0.0.1"  # fallback: "this computer, talking to itself"
    finally:
        s.close()
    return ip


def show_my_own_message(my_name, message):
    """Replace the plain line we just typed with a nice "<name>: message" version."""
    # \033[F  = move the cursor up to the line we just typed
    # \033[K  = erase that line
    # Then we print it again, this time with our name in front.
    print(f"\033[F\033[K<{my_name}>: {message}")


# ----------------------------------------------------------------------------
#  HOST side  (the "meeting room" that everyone connects to)
# ----------------------------------------------------------------------------

# The list of everyone connected to us. We use a "lock" so two threads never
# mess with this list at the exact same moment.
guests = []
guests_lock = threading.Lock()


def send_to_everyone(text, skip=None):
    """Pass a line of text along to every connected guest (except maybe one)."""
    with guests_lock:
        for guest in list(guests):
            if guest is skip:
                continue
            try:
                guest.sendall((text + "\n").encode())
            except Exception:
                pass  # if one guest is gone, keep going for the others


def handle_one_guest(sock):
    """Runs once per guest: read their messages and share them with the room."""
    # A friendly way to read one line at a time from the network.
    reader = sock.makefile("r", encoding="utf-8")

    # The very first line a guest sends us is their name.
    name = reader.readline().strip() or "Someone"

    joined = f"  ✦ {name} joined the chat ✦"
    print(joined)
    send_to_everyone(joined, skip=sock)

    # Now keep reading their messages until they leave.
    for line in reader:
        line = line.rstrip("\n")
        print(line)                       # show it on the host's screen
        send_to_everyone(line, skip=sock)  # and pass it to all the other guests

    # They disconnected: remove them and tell the room.
    with guests_lock:
        if sock in guests:
            guests.remove(sock)
    left = f"  ✦ {name} left the chat ✦"
    print(left)
    send_to_everyone(left)
    sock.close()


def accept_new_guests(server):
    """Keep waiting for new people to join, forever, in the background."""
    while True:
        try:
            sock, addr = server.accept()
        except Exception:
            break
        with guests_lock:
            guests.append(sock)
        # Give each guest their own helper thread so everyone is served at once.
        threading.Thread(target=handle_one_guest, args=(sock,), daemon=True).start()


def run_host(my_name):
    """Become the HOST: open the room and start welcoming guests."""
    my_ip = get_my_ip()

    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind(("0.0.0.0", PORT))
    server.listen(5)  # up to 5 people can be knocking at the same instant

    # Start welcoming guests in the background so WE can chat too.
    threading.Thread(target=accept_new_guests, args=(server,), daemon=True).start()

    clear_screen()
    print("=" * 55)
    print(f"  You are hosting the chat room!")
    print(f"  Tell your friends to connect to:  {my_ip}")
    print("  Type a message and press Enter.  Type  /quit  to leave.")
    print("=" * 55)
    print()

    # When the host types, share it with every guest.
    chat_input_loop(my_name, lambda text: send_to_everyone(text))

    # Host is leaving: politely close the room.
    send_to_everyone(f"  ✦ {my_name} (the host) closed the room ✦")
    with guests_lock:
        for guest in guests:
            guest.close()
    server.close()


# ----------------------------------------------------------------------------
#  GUEST side  (connects to the host's room)
# ----------------------------------------------------------------------------

def listen_to_room(sock):
    """Runs in the background: print every message the room sends us."""
    reader = sock.makefile("r", encoding="utf-8")
    for line in reader:
        print(line.rstrip("\n"))
    print("\n  ✦ The chat room closed. ✦")


def run_guest(my_name):
    """Become a GUEST: join the host's room."""
    partner_ip = input("  Enter the host's IP address: ").strip()

    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    print("  Knocking on the door...")
    try:
        sock.connect((partner_ip, PORT))
    except Exception:
        print("  Could not reach that address. Is the host waiting? Same Wi-Fi?")
        return

    # The first thing we send is our name, so the room knows who we are.
    sock.sendall((my_name + "\n").encode())

    # Listen for the room's messages in the background so we can type too.
    threading.Thread(target=listen_to_room, args=(sock,), daemon=True).start()

    clear_screen()
    print("=" * 55)
    print("  You joined the chat room! 🎉")
    print("  Type a message and press Enter.  Type  /quit  to leave.")
    print("=" * 55)
    print()

    # When we type, send it to the host, who shares it with everyone.
    chat_input_loop(my_name, lambda text: sock.sendall((text + "\n").encode()))
    sock.close()


# ----------------------------------------------------------------------------
#  The shared "type forever" loop used by both host and guest
# ----------------------------------------------------------------------------

def chat_input_loop(my_name, send_it):
    """Ask us for messages forever, until we type /quit."""
    while True:
        try:
            message = input()
        except (EOFError, KeyboardInterrupt):
            break

        if message == "/quit":
            break
        if message == "":
            continue  # ignore empty lines

        show_my_own_message(my_name, message)      # show it nicely on OUR screen
        try:
            send_it(f"<{my_name}>: {message}")      # send it to everyone else
        except Exception:
            print("  ✦ The connection was lost. ✦")
            break


# ----------------------------------------------------------------------------
#  The menu
# ----------------------------------------------------------------------------

def main():
    enable_fancy_text()
    clear_screen()
    print("=" * 55)
    print("          Welcome to P2P Group Chat!  🗨️")
    print("=" * 55)
    print()

    my_name = input("  What is your name? ").strip() or "Anonymous"

    print()
    print("  What would you like to do?")
    print("    1 - Wait for a connection  (host the room)")
    print("    2 - Connect                (join a room)")
    print()
    choice = input("  Choose 1 or 2: ").strip()

    if choice == "1":
        run_host(my_name)
    elif choice == "2":
        run_guest(my_name)
    else:
        print("  Please run again and choose 1 or 2.")
        return

    print("\n  Chat ended. See you next time! 👋")


if __name__ == "__main__":
    main()
