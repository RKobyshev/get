import pwm_dac as P
import signal_gen as sg

a = 3.2
sf = 10
saf = 1000

try:
    dac = P.pwmdac(12, 200, 3.3)
    t = 0.0
    while True:
        v = (sg.get_sin_wave_ampl(sf, t))*a
        dac.setv(v)
        sg.wait_for_sampling_period(saf)
        t+=1/saf
finally:
    dac.deinit()