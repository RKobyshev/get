import r2r_adc as adc
import time
import adc_plot

ADC = adc.R2R_ADC(3.297, ctime=0.0001)
V = []
T = []
try:
    st = time.time()
    while time.time() - st < 5:
        V.append(ADC.get_sar_v())
        T.append(time.time() - st)
    adc_plot.vt(T, V, 3.297)
    adc_plot.g(T)
finally: ADC.deinit()