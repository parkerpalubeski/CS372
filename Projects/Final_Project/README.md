# Final Project: Multiuser Chat Server and Client

This is a chat room server and client program. A server is started and serves multiple clients, displaying other users' messages and their own. It also alerts users when a new user connects, or a connected user disconnects.

## Usage

To run this program there are two commands you must run. Make sure they are in different command line windows.

The first is:

```
python chat_server.py [port]
```
The server command only takes one argument. `port` is the port the server will open. 

The second command is:
```
python chat_client.py [nick] [addr] [port]
```
This command takes three arguments. `nick` is the nickname that will appear in the chat. `addr` is the address you will be connecting to. If running on the same machine, simply enter *localhost*. `port` is the port number. Ensure this number is identical to the number used when you started the server.

## Modules

### chat_client
This is the client program that initiates a connection to the server and sends packets from keyboard input, while simultaneously receiving packets from the server and displaying them to the user. 

### chat_server
This is the server program that handles information flow between clients. It receives packets from a client, then broadcasts them to all other users.

### chatui
Helper functions to make the UI for the chatbox work. This is imported by `chat_client`

### encode_packet
Because both `chat_server` and `chat_client` encode packets the same way, this is stored as a helper function in this module. Both `chat_server` and `chat_client` import this.