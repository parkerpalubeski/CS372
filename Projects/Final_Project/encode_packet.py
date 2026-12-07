#shared module for chat_client and chat_server. This is only to organize it more cleanly.

import json
import struct


#encode the packet into utf-8 json
def encode_packet(obj: dict) -> bytes:
    payload = json.dumps(obj).encode("utf-8")
    header = struct.pack("!H", len(payload))
    return header + payload