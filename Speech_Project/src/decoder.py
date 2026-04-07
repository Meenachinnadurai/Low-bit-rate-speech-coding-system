# decoder.py

import numpy as np

def decode(encoded):
    coeffs = encoded["coefficients"]
    length = encoded["length"]

    # Generate excitation (simple white noise)
    excitation = np.random.randn(length)

    # Reconstruct signal using LPC synthesis
    output = np.zeros(length)

    for i in range(len(coeffs), length):
        output[i] = excitation[i]
        for j in range(1, len(coeffs)):
            output[i] -= coeffs[j] * output[i-j]

    return output