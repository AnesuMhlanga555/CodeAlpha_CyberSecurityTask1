# networksniffer
import socket
import threading
from collections import Counter
from datetime import datetime


# Configuration

HOST = "127.0.0.1"
PORT = 5000

stats = Counter()
lock = threading.Lock()


def log_packet(protocol, src, dst, details=""):

    with lock:
        stats[protocol] += 1
        stats["TOTAL"] += 1

    print(
        f"{datetime.now():%H:%M:%S} | "
        f"{protocol:5} | {src} -> {dst} {details}"
    )

# UDP capture function
def capture_udp(udp_server):
    while True:
        payload, addr = udp_server.recvfrom(65535)
        log_packet(
            "UDP",
            f"{addr[0]}:{addr[1]}",
            f"{HOST}:{PORT + 1}",
            f"| {len(payload)} bytes: {payload[:80]!r}"
        )

def capture():

    print("\nNETWORK SNIFFER")
    print("----------------------------")
    print(f"Monitoring: {HOST}:{PORT}")
    print("Protocols: TCP, UDP")

    tcp_server = None
    udp_server = None

    try:
        tcp_server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        tcp_server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        tcp_server.bind((HOST, PORT + 10))
        tcp_server.listen()

        udp_server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        udp_server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        udp_server.bind((HOST, PORT + 1))

        udp_thread = threading.Thread(
            target=capture_udp,
            args=(udp_server,),
            daemon=True
        )
        udp_thread.start()

        print(f"TCP monitor listening on {HOST}:{PORT + 10}")
        print(f"UDP monitor listening on {HOST}:{PORT + 1}")

        while True:
            conn, addr = tcp_server.accept()

            log_packet(
                "TCP",
                f"{addr[0]}:{addr[1]}",
                f"{HOST}:{PORT + 10}",
                "| Connection accepted"
            )

            conn.close()

    except KeyboardInterrupt:
        print("\nCAPTURE SUMMARY")
        print("----------------------------")

        for protocol, count in stats.items():
            print(f"{protocol}: {count}")

    finally:
        if tcp_server:
            tcp_server.close()
        if udp_server:
            udp_server.close()


if __name__ == "__main__":
    capture()
