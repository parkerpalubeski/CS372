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