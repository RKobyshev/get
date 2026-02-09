import RPi.GPIO as GPIO
import time
GPIO.setmode(GPIO.BCM)
led = 26
det = 6
GPIO.setup(led, GPIO.OUT)
GPIO.setup(det, GPIO.IN)
while True:
    GPIO.output(led, not GPIO.input(det))