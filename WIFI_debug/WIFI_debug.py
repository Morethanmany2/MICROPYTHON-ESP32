import network
import time

ssid = "Aditya_1"
password = "ghefukat"

wlan = network.WLAN(network.STA_IF)
wlan.active(True)

print("Connecting to WiFi...")

wlan.connect(ssid, password)

for i in range(15):
    if wlan.isconnected():
        break
    print("Still connecting...")
    time.sleep(1)

if wlan.isconnected():
    print("Connected! IP:", wlan.ifconfig()[0])
else:
    print("❌ Failed to connect")