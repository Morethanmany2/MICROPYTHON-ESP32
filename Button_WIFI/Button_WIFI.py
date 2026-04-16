import network
import socket
from machine import Pin
import time

ssid = "Your_WIFI_Name"
password = "WIFI_Password"

led = Pin(25, Pin.OUT)

# Connect WiFi
wlan = network.WLAN(network.STA_IF)
wlan.active(True)
wlan.connect(ssid, password)

while not wlan.isconnected():
    print("Connecting...")
    time.sleep(1)

ip = wlan.ifconfig()[0]
print("Connected! IP:", ip)

# Setup server
addr = socket.getaddrinfo(ip, 80)[0][-1]
s = socket.socket()
s.bind(addr)
s.listen(1)
s.settimeout(5)   # 🔥 important

print("Server running...")

while True:
    try:
        cl, addr = s.accept()
        print("Client connected from", addr)

        request = cl.recv(1024)
        request = str(request)
        print("Request:", request)

        if '/on' in request:
            led.on()
        if '/off' in request:
            led.off()

        response = """HTTP/1.1 200 OK

<html>
<body>
<h2>ESP32 LED Control</h2>
<a href="/on"><button>ON</button></a>
<a href="/off"><button>OFF</button></a>
</body>
</html>
"""

        cl.send(response)
        cl.close()

    except Exception as e:
        print("Error:", e)