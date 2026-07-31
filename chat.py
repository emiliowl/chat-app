"""
chat.py  -  A tiny peer-to-peer chat app  🗨️

This is your FIRST network program!
Two computers talk to each other directly, with no server in the middle.

How it works (the big idea):
  - One player chooses "Wait for a connection" and becomes the HOST.
    The host tells you its IP address (like a home address for computers).
  - The other player chooses "Connect", types that IP address,
    and knocks on the host's door.
  - The host says "yes" to let them in, and then... you chat! 🎉

We only use tools that come WITH Python, so nothing to install:
  - socket  -> lets computers send bytes to each other over the network
  - threading -> lets us listen and type AT THE SAME TIME
  - os      -> lets us clear the screen
"""

import socket
import threading
import subprocess
import os

# The "door number" both computers agree to use. Any number 1024-65535 is fine.
# (We avoid 5000/7000 because Mac's AirPlay already uses those.)
PORT = 12345


def clear_screen():
    """Wipe the terminal so the chat starts on a clean page."""
    # 'cls' on Windows, 'clear' on Mac/Linux.
    subprocess.run("cls" if os.name == "nt" else "clear", shell=True)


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


def wait_for_connection():
    """Become the HOST: open the door and wait for a friend to knock."""
    my_ip = get_my_ip()

    # Create a "listening" socket and reserve our door number.
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind(("0.0.0.0", PORT))   # listen on all our network connections
    server.listen(1)                 # allow 1 friend to knock

    print()
    print(f"  Waiting for connections on  {my_ip}")
    print("  (tell your friend this address, then wait...)")
    print()

    # This line PAUSES here until someone connects.
    conn, addr = server.accept()
    friend_ip = addr[0]

    # Ask the host if they want to let this person in.
    answer = input(f"  Incoming connection from {friend_ip}. Do you accept? (y/n): ")
    if answer.strip().lower().startswith("y"):
        conn.sendall(b"ACCEPTED")   # tell the friend "come in!"
        server.close()
        return conn
    else:
        conn.sendall(b"REJECTED")   # tell the friend "not today"
        conn.close()
        server.close()
        return None


def connect_to_partner():
    """Become the GUEST: knock on the host's door and ask to come in."""
    partner_ip = input("  Enter your partner's IP address: ").strip()

    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    print("  Knocking on the door... waiting for your partner to accept...")

    try:
        client.connect((partner_ip, PORT))
    except Exception:
        print("  Could not reach that address. Is your partner waiting? Same Wi-Fi?")
        return None

    # Wait to hear if the host let us in.
    reply = client.recv(1024).decode()
    if reply == "ACCEPTED":
        return client
    else:
        print("  Your partner did not accept the connection.")
        client.close()
        return None


def receive_messages(conn):
    """Runs in the background: keep listening and print whatever arrives."""
    while True:
        try:
            data = conn.recv(1024)
        except Exception:
            break
        if not data:                       # empty means the friend left
            print("\n  * Your partner left the chat. *")
            break
        print(data.decode())


def chat(conn, my_name):
    """The main chat screen: a clean page, messages fall down row by row."""
    clear_screen()
    print("=" * 50)
    print("  Connected! Type a message and press Enter.")
    print("  Type  /quit  to leave the chat.")
    print("=" * 50)
    print()

    # Start a helper that listens for the friend's messages in the background,
    # so we can type and receive at the same time.
    listener = threading.Thread(target=receive_messages, args=(conn,), daemon=True)
    listener.start()

    # Keep asking us for messages "forever" until we type /quit.
    while True:
        try:
            message = input()
        except (EOFError, KeyboardInterrupt):
            break

        if message == "/quit":
            break

        try:
            conn.sendall(f"{my_name}: {message}".encode())
        except Exception:
            print("  * The connection was lost. *")
            break

    conn.close()


def main():
    """Show the menu and start the right kind of connection."""
    clear_screen()
    print("=" * 50)
    print("        Welcome to P2P Chat!  🗨️")
    print("=" * 50)
    print()

    my_name = input("  What is your name? ").strip() or "Anonymous"

    print()
    print("  What would you like to do?")
    print("    1 - Wait for a connection  (be the host)")
    print("    2 - Connect                (join a friend)")
    print()
    choice = input("  Choose 1 or 2: ").strip()

    if choice == "1":
        conn = wait_for_connection()
    elif choice == "2":
        conn = connect_to_partner()
    else:
        print("  Please run again and choose 1 or 2.")
        return

    # If we have a connection, start chatting!
    if conn:
        chat(conn, my_name)
        print("\n  Chat ended. See you next time! 👋")


if __name__ == "__main__":
    main()
