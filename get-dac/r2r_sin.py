import r2r_dac as r2r
import signal_gen as sg

a = 3.2
sf = 10
saf = 1000

try:
    dac = r2r.r2r_dac(r2r.leds, 3.3)
    t = 0.0
    while True:
        v = a*(sg.get_sin_wave_ampl(sf, t))
        dac.setv(v)
        sg.wait_for_sampling_period(saf)
        t+=1/saf
finally:
    dac.deinit()