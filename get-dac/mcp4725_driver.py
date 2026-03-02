import smbus
class MCP4725:
    def __init__(self, dr, ad = 0x61, verb=True):
        self.bus = smbus.SMBus(1)
        self.ad = ad
        self.wm = 0x00
        self.pds = 0x00
        self.verb = verb
        self.dr = dr
    def deinit(self):self.bus.close()
    def setn(self, n):
        if not isinstance(n, int): print("no float allowed")
        if not (0<=n<=4095):print("out of range")
        fb = self.wm | self.pds | n >> 8
        sb = n & 0xFF
        self.bus.write_byte_data(0x61, fb, sb)
        if self.verb:print(f"Number: {n}, send data: [0x{(self.ad << 1):02X}, 0x{fb:02X}, 0x{sb:02X}\n")
    def setv(self, v):
        if (0<=v<=self.dr):
            n = int((v/self.dr)*4095)
            self.setn(n)
        else:
            v=0 
            n=0
            self.setn(0)
if __name__ == "__main__":
    try:
        dac = MCP4725(dr=4.2, ad = 0x61, verb=True)
        while True:
            try:
                v = float(input("Input voltage:"))
                dac.setv(v)
            except ValueError:print("wrong value")
    except KeyboardInterrupt:
        dac.deinit()
