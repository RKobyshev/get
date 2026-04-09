import numpy as np
import time

def get_sin_wave_ampl(f, t):
    n = np.sin(2*np.pi*f*t)
    return (n+1)/2
def wait_for_sampling_period(sampl_f):
    time.sleep(1/sampl_f)