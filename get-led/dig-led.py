import RPi.GPIO as GPIO
import time
GPIO.setmode(GPIO.BCM)
l=26
GPIO.setup(l, GPIO.OUT)
s = 0
t = 1
while True:
    GPIO.output(l, s)
    s = not s
    time.sleep(t)