import smbus
import time

class MCP3021:
    def __init__(self, dr, v= False):
        self.bus = smbus.SMBus(1)
        self.dr = dr
        self.address = 0x4D
        self.v = v
    def deinit(self):self.bus.close()
    def getn(self):
        data = self.bus.read_word_data(self.address, 0)
        lower_data_bite = data >> 8
        upper_data_bite = data & 0xFF
        n = ((upper_data_bite << 6) | (lower_data_bite >> 2))
        return n
    def getv(self):return self.getn()*self.dr / 1023

if __name__ == "__main__":
    adc = MCP3021(dr=5.0)
    try:
        while True:
            print(adc.getv())
            time.sleep(1)
    finally:
        adc.deinit()
