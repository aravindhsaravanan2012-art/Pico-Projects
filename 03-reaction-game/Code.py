from machine import Pin, I2C
import time, random

led = Pin(16, Pin.OUT)
p1 = Pin(15, Pin.IN, Pin.PULL_UP)
p2 = Pin(13, Pin.IN, Pin.PULL_UP)

# ---- screen setup ----
i2c = I2C(1, sda=Pin(6), scl=Pin(7), freq=100000)
ADDR = i2c.scan()[0]

def nibble(data, rs):
    b = (data & 0xF0) | rs | 0x08      # 0x08 = backlight on
    i2c.writeto(ADDR, bytes([b | 0x04]))
    i2c.writeto(ADDR, bytes([b]))

def send(value, rs=0):
    nibble(value, rs)
    nibble(value << 4, rs)
    time.sleep_ms(2)

time.sleep_ms(50)
for start_up in (0x30, 0x30, 0x30, 0x20):
    nibble(start_up, 0)
    time.sleep_ms(5)
for cmd in (0x28, 0x0C, 0x06, 0x01):
    send(cmd)

def show(line1, line2=""):
    for address, text in ((0x80, line1), (0xC0, line2)):
        send(address)
        for ch in "{:<16}".format(text)[:16]:
            send(ord(ch), 1)

# ---- game ----
score = [0, 0]

while True:
    led.off()
    while p1.value() == 0 or p2.value() == 0:
        time.sleep_ms(10)
    show("Get ready...", "P1:{}  P2:{}".format(score[0], score[1]))
    time.sleep(1)

    go_time = time.ticks_add(time.ticks_ms(), random.randint(1000, 5000))
    early = None
    while time.ticks_diff(go_time, time.ticks_ms()) > 0 and early is None:
        if p1.value() == 0:
            early = 0
        elif p2.value() == 0:
            early = 1

    if early is not None:
        winner = 1 - early
        message = "P{} too early!".format(early + 1)
    else:
        led.on()
        start = time.ticks_ms()
        while p1.value() and p2.value():
            pass
        ms = time.ticks_diff(time.ticks_ms(), start)
        winner = 0 if p1.value() == 0 else 1
        message = "Time: {} ms".format(ms)

    score[winner] += 1
    show("Player {} wins!".format(winner + 1), message)
    time.sleep(3)

