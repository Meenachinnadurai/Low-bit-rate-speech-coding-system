# utils.py

import numpy as np
from scipy.io import wavfile

def load_audio(path):
    rate, data = wavfile.read(path)
    data = data.astype(np.float32)
    data = data / np.max(np.abs(data))  # Normalize
    return data, rate

def save_audio(path, signal, rate):
    signal = signal / np.max(np.abs(signal))  # Normalize
    wavfile.write(path, rate, signal.astype(np.float32))