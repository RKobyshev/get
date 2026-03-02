import mcp4725_driver as mcp
import signal_gen as sg

a =3.0
sf = 10
saf = 1000

try:
    dac = mcp.MCP4725(5.0)
    t = 0.0
    while True:
        v = a*(sg.get_sin_wave_ampl(sf, t))
        dac.setv(v)
        sg.wait_for_sampling_period(saf)
        t+=1/saf
finally:
    dac.deinit()