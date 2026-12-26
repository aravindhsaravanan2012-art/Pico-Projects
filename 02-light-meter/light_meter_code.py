from machine import Pin, PWM, ADC
import time

light = ADC(28)          # photoresistor on GP28
servo = PWM(Pin(15))     # servo signal on GP16
servo.freq(50)

DARK = 2000      # your reading with the room light off
BRIGHT = 50000   # your reading with the room light on

def set_angle(angle):
    pulse_us = 500 + angle * 2000 // 180
    servo.duty_ns(pulse_us * 1000)

while True:
    value = light.read_u16()
    level = (value - DARK) / (BRIGHT - DARK)
    level = min(max(level, 0), 1)      # keep between 0 and 1
    set_angle(int(180 - level * 180))
    print("Light:", value, "->", int(level * 100), "%")
    time.sleep(0.2)
