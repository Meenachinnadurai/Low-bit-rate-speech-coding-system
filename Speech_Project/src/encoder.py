# encoder.py

from lpc import lpc_coefficients

def encode(signal):
    coeffs = lpc_coefficients(signal)
    encoded = {
        "coefficients": coeffs,
        "length": len(signal)
    }
    return encoded