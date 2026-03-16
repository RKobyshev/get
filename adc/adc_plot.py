import matplotlib.pyplot as plt

def vt(t,v,m):
    plt.figure(figsize=(10,6))
    plt.plot(t, v)
    plt.xlabel("t")
    plt.ylabel(("V"))
    plt.grid(True)
    plt.show()
def g(t):
    s = []
    for i in range(1, len(t)):s.append(t[i] - t[i-1])
    plt.figure(figsize=(10,6))
    plt.hist(s)
    plt.xlabel("dt")
    plt.ylabel(("N"))
    plt.grid(True)
    plt.show()