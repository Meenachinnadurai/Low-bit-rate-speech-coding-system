import sounddevice as sd
from scipy.io.wavfile import write

# get device info
device_id = 1
info = sd.query_devices(device_id, 'input')
fs = int(info['default_samplerate'])   # <-- important

seconds = 5

print(f"Using sample rate: {fs}")
print("Recording starts in 2 seconds...")
sd.sleep(2000)

print("Speak now!")
audio = sd.rec(int(seconds * fs), samplerate=fs, channels=1, device=device_id)
sd.wait()

write("input.wav", fs, audio)

print("Saved as input.wav")
