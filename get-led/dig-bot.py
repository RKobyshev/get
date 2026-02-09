import RPi.GPIO as GPIO
import time
GPIO.setmode(GPIO.BCM)
led = 26
b = 13
GPIO.setup(b, GPIO.IN)
GPIO.setup(led, GPIO.OUT)
s = 0
while True:
    if GPIO.input(b):
        s = not s
        GPIO.output(led, s)
        time.sleep(0.2)