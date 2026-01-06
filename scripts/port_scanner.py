import socket

target = input("IP ou domaine: ")
ports = [21, 22, 80, 443]

for port in ports:
    s = socket.socket()
    s.settimeout(1)
    try:
        s.connect((target, port))
        print(f"[+] Port {port} ouvert")
    except:
        print(f"[-] Port {port} fermé")
    s.close()
