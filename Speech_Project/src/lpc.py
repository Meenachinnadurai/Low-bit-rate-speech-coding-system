# lpc.py

import numpy as np

def autocorrelation(signal, order):
    result = np.correlate(signal, signal, mode='full')
    mid = len(result) // 2
    return result[mid:mid+order+1]

def levinson_durbin(r, order):
    a = np.zeros(order+1)
    e = r[0]

    for i in range(1, order+1):
        acc = sum([a[j]*r[i-j] for j in range(1, i)])
        k = (r[i] - acc) / e

        a[i] = k
        for j in range(1, i):
            a[j] = a[j] - k * a[i-j]

        e *= (1 - k**2)

    return a

def lpc_coefficients(signal, order=10):
    r = autocorrelation(signal, order)
    a = levinson_durbin(r, order)
    return a