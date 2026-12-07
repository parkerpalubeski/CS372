# Portscan All Common Ports
This command will portscan 1000 of the most common ports:
```
nmap localhost
```
What’s the output?
### Answer:
```
Nmap scan report for localhost (127.0.0.1)
Host is up (0.000070s latency).
Other addresses for localhost (not scanned): ::1
Not shown: 998 closed tcp ports (conn-refused)
PORT    STATE SERVICE
80/tcp  open  http
631/tcp open  ipp

Nmap done: 1 IP address (1 host up) scanned in 0.03 seconds
```

# Portscan All Ports
This will scan all the ports–starting from 0 on:
```
nmap -p0- localhost
```
What’s the output?
### Answer
```
Nmap scan report for localhost (127.0.0.1)
Host is up (0.000053s latency).
Other addresses for localhost (not scanned): ::1
Not shown: 65528 closed tcp ports (conn-refused)
PORT      STATE SERVICE
80/tcp    open  http
631/tcp   open  ipp
6463/tcp  open  unknown
11434/tcp open  unknown
40977/tcp open  unknown
43137/tcp open  unknown
43459/tcp open  unknown
57343/tcp open  unknown
```

Nmap done: 1 IP address (1 host up) scanned in 1.80 seconds

*Out of curiosity, I ran `ss -tulnp | grep -E ':(6463|11434|40977|43137|43459|57343)\b'` to see what was using these. It was basically VsCode, Steam, and Discord*

# Run a Server and Portscan
Run any TCP server program that you wrote this quarter on some port.

Run the all-port scan again (above).

* Notice your server’s port in the output!

* Does your server crash with a “Connection reset” error? If so, why? If not, speculate on why this might happen even if you didn’t see it from your server. (See the Port Scanning chapter for this!)

### Answer
```
Nmap scan report for localhost (127.0.0.1)
Host is up (0.000053s latency).
Other addresses for localhost (not scanned): ::1
Not shown: 65527 closed tcp ports (conn-refused)
PORT      STATE SERVICE
80/tcp    open  http
631/tcp   open  ipp
3480/tcp  open  plethora
6463/tcp  open  unknown
11434/tcp open  unknown
40977/tcp open  unknown
43137/tcp open  unknown
43459/tcp open  unknown
57343/tcp open  unknown

Nmap done: 1 IP address (1 host up) scanned in 1.80 seconds
```
*3480 was the port I used. So it appears there as the service `plethora`*

The server did crash with a `ConnectionResetError:` error. This is because once the portscanner learns the port is open with a `SYN-ACK` reply, it sends an `RST` to the socket. When a program (such as the one I ran) calls `recv()` on a socket that received an `RST` without accounting for that edge case, it returns a `ConnectionResetError` like I saw.