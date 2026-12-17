# Network Monitoring Test App

`app.py` provides a temporary local ground for network sniffing and traffic monitoring practice. It is a Flask-based test server that records incoming HTTP requests and exposes endpoints for generating  TCP and UDP traffic.

This application is intended for  local testing only. It does not perform low-level packet capture or inspect traffic outside the application endpoints.

## Features

- Runs a Flask server locally on `127.0.0.1:5000`
- Logs incoming HTTP requests as TCP activity
- Provides a `/udp` endpoint that sends a small UDP packet to `127.0.0.1:5001`
- Tracks TCP, UDP, and total activity counts
- Displays monitored traffic in the terminal
- Exposes JSON endpoints for status and activity statistics

## Requirements

- Python 3
- Flask



## Running the App

Start the temporary sniffing environment:

python app.py

The server will be available at `http://127.0.0.1:5000`.

## Test Endpoints

- `/` - Returns server status and generates a monitored TCP request
- `/tcp` - Simulates a TCP request response
- `/udp` - Sends a UDP test packet and records the activity
- `/stats` - Returns JSON traffic counters
- `/status` - Returns server host and port information

Example checks:


curl http://127.0.0.1:5000/
curl http://127.0.0.1:5000/tcp
curl http://127.0.0.1:5000/udp
curl http://127.0.0.1:5000/stats

## Notes

- `task1_networksniffer.py` is a separate TCP/UDP activity monitor for the same local address range.
