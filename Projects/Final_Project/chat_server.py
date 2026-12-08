# Example usage:
#
# python chat_server.py 3490

import sys
import socket
import select
import struct
import json
from encode_packet import encode_packet

#unpack/decode packets
def extract_packets(buf):
    packets = []
    while len(buf) >= 2:
        msg_len = struct.unpack("!H", buf[:2])[0]
        if len(buf) < 2 + msg_len:
            break
        raw_payload = bytes(buf[2 : 2 + msg_len])
        del buf[:2 + msg_len] 
        packets.append(json.loads(raw_payload.decode("utf-8")))
    return packets

#function for broadcasting to all sockets
def broadcast(msg_bytes, sockets, exclude=None):
    for sock in sockets[1:]:
        if sock is not exclude:
            try:
                sock.sendall(msg_bytes)
            except OSError:
                pass

#function for disconnecting the client
def disconnect_client(sock, sockets, addrs, buffers, nicks):
    addr = addrs.pop(sock, None)
    buffers.pop(sock, None)
    nick = nicks.pop(sock, None)
    if sock in sockets:
        sockets.remove(sock)
    try:
        sock.close()
    except OSError:
        pass
    if addr is not None:
        print(f"{addr}: disconnected")
    if nick is not None:
        broadcast(encode_packet({"type": "leave", "nick": nick}), sockets)

#server loop
def run_server(port):
    server_socket = socket.socket()
    server_socket.bind(("", port))
    server_socket.listen()
    sockets = [server_socket]
    addrs = {}
    buffers = {}
    nicks = {}

    while True:
        readable, _, _ = select.select(sockets, {}, {})

        for sock in readable:
            if sock is server_socket:  # connect
                client_socket, _ = server_socket.accept()
                addr = client_socket.getpeername()
                sockets.append(client_socket)
                addrs[client_socket] = addr
                buffers[client_socket] = bytearray()
                print(f"{addr}: connected")
            else:
                addr = addrs.get(sock)
                data = sock.recv(4096)

                if not data:
                    disconnect_client(sock, sockets, addrs, buffers, nicks)
                    continue

                buf = buffers[sock]
                buf.extend(data)

                try:
                    messages = extract_packets(buf)
                except (UnicodeDecodeError, json.JSONDecodeError):
                    print("nope")
                    disconnect_client(sock, sockets, addrs, buffers, nicks)
                    continue

                for msg in messages:
                    msg_type = msg.get("type")
                    if msg_type == "hello" and "nick" in msg:
                        nicks[sock] = msg["nick"]
                        broadcast(
                            encode_packet({"type": "join", "nick": msg["nick"]}),
                            sockets,
                        )
                    elif msg_type == "chat" and "message" in msg:
                        sender_nick = nicks.get(sock, str(addr))
                        print(f"{sender_nick}: {msg['message']}")
                        broadcast(encode_packet({"type": "chat", "nick": sender_nick, "message": msg["message"],}), sockets) #literally HOW did i delete the sockets argument between testing and submission???
    pass


#server usage message, from prior project
def usage():
    print("usage: select_server.py port", file=sys.stderr)

def main(argv):
    try:
        port = int(argv[1])
    except:
        usage()
        return 1

    run_server(port)

if __name__ == "__main__":
    sys.exit(main(sys.argv))