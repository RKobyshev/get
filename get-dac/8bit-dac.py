import RPi.GPIO as GPIO
GPIO.setmode(GPIO.BCM)
leds = [16, 20, 21, 25, 26, 17, 27, 22]
GPIO.setup(leds, GPIO.OUT)
GPIO.output(leds, 0)
def db(n): return [int(i) for i in bin(n)[2:].zfill(8)]
def vton(v):
    if not (0<=v<=3.108):
        v=0
        print("out of range")
    return int(255*v/3.108)

try:
    while True:
        v = input()
        try:
            V = float(v)
            bv = db(vton(float(v)))
            GPIO.output(leds, bv)
        except ValueError: print(f"{v} is not a num")
        
finally:
    GPIO.output(leds, 0)
    GPIO.cleanup()