from machine import Pin, PWM, time_pulse_us
import time

trig = Pin(17, Pin.OUT)
echo = Pin(16, Pin.IN)
led = Pin(13, Pin.OUT)
servo = PWM(Pin(15))
servo.freq(50)

ALERT_CM = 30

def set_angle(angle):
    pulse_us = 500 + angle * 2000 // 180
    servo.duty_ns(pulse_us * 1000)

def distance_cm():
    trig.low()
    time.sleep_us(2)
    trig.high()
    time.sleep_us(10)
    trig.low()
    t = time_pulse_us(echo, 1, 30000)
    return None if t < 0 else t * 0.0343 / 2

def check(angle):
    set_angle(angle)
    time.sleep_ms(60)
    d = distance_cm()
    if d is not None and d < ALERT_CM:
        print("TARGET at", angle, "deg,", round(d), "cm")
        led.on()
        while d is not None and d < ALERT_CM:  # lock on
            led.toggle()
            time.sleep_ms(100)
            d = distance_cm()
    led.off()

while True:
    for a in range(20, 161, 5):
        check(a)
    for a in range(160, 19, -5):
        check(a)
