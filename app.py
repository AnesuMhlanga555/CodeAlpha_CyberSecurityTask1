#flask server
from flask import Flask, jsonify, request
import socket
import threading
from datetime import datetime

app = Flask(__name__)

HOST = "127.0.0.1"
PORT = 5000

stats = {
    "TCP": 0,
    "UDP": 0,
    "TOTAL": 0
}

lock = threading.Lock()


def record(protocol, source, destination, details=""):

    with lock:
        stats[protocol] += 1
        stats["TOTAL"] += 1

    print(
        f"{datetime.now():%H:%M:%S} | "
        f"{protocol} | {source} -> {destination} {details}"
    )


@app.before_request
def monitor_tcp():

    record(
        "TCP",
        request.remote_addr,
        f"{HOST}:{PORT}",
        request.method + " " + request.path
    )


@app.route("/")
def home():
    return jsonify({
        "message": "Network Monitoring Flask Server",
        "status": "Running"
    })


@app.route("/tcp")
def tcp():
    with socket.create_connection((HOST, PORT + 10), timeout=2):
        pass

    return jsonify({
        "protocol": "TCP",
        "message": "TCP connection sent"
    })


@app.route("/udp")
def udp():

    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

    try:
        message = b"UDP packet test"

        sock.sendto(message, (HOST, PORT + 1))

        record(
            "UDP",
            HOST,
            f"{HOST}:{PORT + 1}",
            "| UDP packet sent"
        )

        return jsonify({
            "protocol": "UDP",
            "message": "UDP packet sent"
        })

    finally:
        sock.close()


@app.route("/stats")
def get_stats():
    with lock:
        return jsonify(stats.copy())


@app.route("/status")
def status():
    return jsonify({
        "server": "Running",
        "host": HOST,
        "port": PORT
    })


if __name__ == "__main__":
    app.run(
        host=HOST,
        port=PORT,
        debug=False
    )
