import RPi.GPIO as GPIO

leds = [16, 20, 21, 25, 26, 17, 27, 22]

def db(n): return [int(i) for i in bin(n)[2:].zfill(8)]
def vton(v):
    if not (0<=v<=3.108):
        v=0
        print("out of range")
    return int(255*v/3.108)
class r2r_dac:
    def __init__(self, bits, rAnge, verbose=False):
        self.bits = bits
        self.rAnge = rAnge
        self.verbose = verbose

        GPIO.setmode(GPIO.BCM)
        GPIO.setup(self.bits, GPIO.OUT, initial=0)
    def deinit(self):
        GPIO.output(self.bits, 0)
        GPIO.cleanup()
    def setn(self, n):
        if (0<=n<=255):GPIO.output(self.bits, db(n))
        else:
            print("out of range")
            return
    def setv(self, V):
        if not (0<=V<=self.rAnge):
            v=0
            print("out of range")
        v = int(255*(V/self.rAnge))
        self.setn(v)

if __name__ == "__main__":
    try:
        dac = r2r_dac(leds, 3.108, True)
        while True:
            # try:
                k = float(input())
                dac.setv(k)
            # except ValueError:print("not a num")
    
    finally:
        dac.deinit()
