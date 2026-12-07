# Example usage:
#
# python select_client.py alice localhost 3490
# python select_client.py bob localhost 3490
# python select_client.py chris localhost 3490
#
# The first argument is a prefix that the server will print to make it
# easier to tell the different clients apart. You can put anything
# there.


import sys
import socket
import threading
import struct
import json
from chatui import init_windows, read_command, print_message, end_windows, get_terminal_lines, position_cursor, clear_line, print_now #included the extra functions because I wanted to lock around specific subfunctions
from encode_packet import encode_packet

COMMANDS = {
    "q": "exit", 
    "exit": "exit",
    "leave": "exit"
}

lock = threading.RLock() #re-entrant version because a normal lock screwed up

def recv_loop(sock, buf, target_len):
    while len(buf) < target_len:
        chunk = sock.recv(4096)
        if not chunk:
            return False
        buf.extend(chunk)
    return True

#
def get_next_packet(sock, buf):
    if not recv_loop(sock, buf, 2):
        return None
    msg_len = struct.unpack("!H", buf[:2])[0]
    if not recv_loop(sock, buf, 2 + msg_len):
        return None
    payload = bytes(buf[2 : 2 + msg_len])
    del buf[: 2 + msg_len]
    return json.loads(payload.decode("utf-8"))

#this returns a formatted version of the 4 different types of packets in the client
def handle_packet(msg):
    msg_type = msg.get("type")
    if msg_type == "chat" and "nick" in msg and "message" in msg:
        return f"{msg['nick']}: {msg['message']}"
    if msg_type == "join" and "nick" in msg:
        return f"*** {msg['nick']} has joined the chat"
    if msg_type == "leave" and "nick" in msg:
        return f"*** {msg['nick']} has left the chat"
    return None

def usage():
    print("usage: chat_client.py prefix host port", file=sys.stderr)

def get_input(prompt):
    with lock:
        lines = get_terminal_lines()
        buf = position_cursor(lines - 1) + clear_line() + prompt
        print_now(buf)


def receive_loop(sock, prefix):
    buf = bytearray()
    while True:
        try:
            msg = get_next_packet(sock, buf)
            if msg is None:
                break
            formatted = handle_packet(msg)
            if formatted is not None:
                with lock:
                    print_message(formatted)
                    get_input(f"{prefix}> ")
        except (OSError, UnicodeDecodeError, json.JSONDecodeError, struct.error):
            break


def main(argv):
    try:
        prefix = argv[1]
        host = argv[2]
        port = int(argv[3])
    except:
        usage()
        return 1

    s = socket.socket()
    s.connect((host, port))
    s.sendall(encode_packet({"type": "hello", "nick": prefix}))

    with lock:
        init_windows()

    threading.Thread(target=receive_loop, args=(s, prefix), daemon=True).start()

    try:
        while True:
            try:
                with lock:
                    get_input(f"{prefix}> ")
                user_input = sys.stdin.readline().strip()
            except EOFError:
                break

            if not user_input:
                continue

            if user_input.startswith("/"):
                if user_input[1:] in COMMANDS and COMMANDS[user_input[1:]] == "exit":
                    with lock:
                        print_message("*** Exiting")
                    break
                continue

            s.sendall(encode_packet({"type": "chat", "message": user_input}))
    finally:
        with lock:
            end_windows()
        s.close()

    return 0

if __name__ == "__main__":
    sys.exit(main(sys.argv))
