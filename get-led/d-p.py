import RPi.GPIO as GPIO
import time
GPIO.setmode(GPIO.BCM)
leds = [16, 12, 25, 17, 27, 23, 22, 24]
GPIO.setup(leds, GPIO.OUT)
GPIO.output(leds, 0)
GPIO.setup(9, GPIO.IN)
GPIO.setup(10, GPIO.IN)
n = 0
def db(x):return[int(i) for i in bin(x)[2:].zfill(8)]
while True:
    if GPIO.input(9) == 1 and GPIO.input(10)==0:
        n+=1
        if n>=2**8:n=0
        print(n, db(n))
        time.sleep(0.2)
        
    if GPIO.input(10) == 1 and GPIO.input(9)==0:
        n-=1
        if n<0:n=2**8-1
        print(n, db(n))
        time.sleep(0.2)
        
    GPIO.output(leds, db(n))
    if GPIO.input(10) == 1 and GPIO.input(9)==1:
        n = 2**8-1
        print(n, db(n))
        time.sleep(0.2)
    GPIO.output(leds, db(n))
    