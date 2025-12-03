import socket

def port_scan(host):
    print(f"Starting Scanning...{host}")
    for p in range (1,1025):
        socket = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
        socket.settimeout(0.5)
        r= socket.connect_ex((host,p))
        if r==0:
            print(f"{p}::open")
port_scan()