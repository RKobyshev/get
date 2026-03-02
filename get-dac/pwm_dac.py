import RPi.GPIO as GPIO
def db(n): return [int(i) for i in bin(n)[2:].zfill(8)]
# leds = [16, 20, 21, 25, 26, 17, 27, 22]
class pwmdac:
    def __init__(self, pin, frec, dr, verbose=False):
        self.pin = pin
        self.frec = frec
        self.dr = dr
        GPIO.setmode(GPIO.BCM)
        GPIO.setup(self.pin, GPIO.OUT, initial=0)
        self.pwm = GPIO.PWM(self.pin, self.frec)
        self.pwm.start(0)

    def deinit(self):
        GPIO.output(self.pin, 0)
        GPIO.cleanup()
    def setv(self, v):
        if ((0<=v <= self.dr)):
            duty = int((v/self.dr)*100)
            print(duty)
            self.pwm.ChangeDutyCycle(duty)
            return
        self.pwm.ChangeDutyCycle(0)
        return

if __name__ == "__main__":
    try:
        dac = pwmdac(12, 200, 3.3, True)
        while True:
            try:
                v = float(input())
                dac.setv(v)
            except ValueError:print("not a num")
    
    finally:
        dac.deinit()
        