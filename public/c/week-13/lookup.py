# DNS: turn a name into a number. Your computer does this before every web request.

import socket

for name in ["firat.edu.tr", "github.com", "google.com", "wikipedia.org"]:
    address = socket.gethostbyname(name)
    print(f"{name:16} → {address}")
