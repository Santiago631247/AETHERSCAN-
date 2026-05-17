import socket

target = input("IP o dominio: ")

ports = [21,22,25,53,80,443,3306]

print(f"\nEscaneando {target}...\n")

for port in ports:
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(1)

    result = sock.connect_ex((target, port))

    if result == 0:
        print(f"[+] Puerto {port} ABIERTO")
    else:
        print(f"[-] Puerto {port} cerrado")

    sock.close()

