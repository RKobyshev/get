import mcp3021_driver as mcp
import time
import adc_plot

adc = mcp.MCP3021(5.0)
V = []
T = []

try:
    st = time.time()
    while time.time() - st < 5:
        V.append(adc.getv())
        T.append(time.time() - st)
    adc_plot.vt(T, V, 3.297)
    adc_plot.g(T)
finally: adc.deinit()