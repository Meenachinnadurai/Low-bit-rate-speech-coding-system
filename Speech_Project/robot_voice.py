import numpy as np
from scipy.io.wavfile import read, write
from scipy.signal import resample
from scipy.linalg import toeplitz

# ---------- convert to telephone quality ----------
fs, speech = read("input.wav")
speech = speech.flatten().astype(float)

target_fs = 8000
num_samples = int(len(speech) * target_fs / fs)
speech = resample(speech, num_samples)
fs = target_fs

speech = speech / np.max(np.abs(speech))

# ---------- LPC ----------
def lpc(frame, p=10):
    frame = frame * np.hamming(len(frame))
    r = np.correlate(frame, frame, mode='full')
    r = r[len(r)//2:]
    R = toeplitz(r[:p])
    a = np.linalg.solve(R, r[1:p+1])
    return a

# ---------- energy ----------
def energy(frame):
    return np.sum(frame**2)

# ---------- zero crossing ----------
def zcr(frame):
    return np.mean(np.abs(np.diff(np.sign(frame))))

# ---------- excitation ----------
def excitation(frame):
    if zcr(frame) < 0.12:       # vowel
        t = np.arange(len(frame))
        return 0.6*np.sin(2*np.pi*120*t/fs)
    else:                        # consonant
        return np.random.randn(len(frame))*0.3

# ---------- synthesis ----------
def synthesize(a, exc):
    y = np.zeros(len(exc))
    for n in range(len(a), len(exc)):
        y[n] = exc[n] + np.sum(a * y[n-len(a):n][::-1])
    return y

# ---------- framing ----------
frame_size = 160
frames = [speech[i:i+frame_size] for i in range(0,len(speech),frame_size) if len(speech[i:i+frame_size])==160]

# ---------- process ----------
output = []

for f in frames:
    a = lpc(f)
    exc = excitation(f)
    y = synthesize(a, exc)
    output.extend(y)

output = np.array(output)
output = output / np.max(np.abs(output))

write("robot_output.wav", fs, output.astype(np.float32))
print("Final robotic speech created → robot_output.wav")
