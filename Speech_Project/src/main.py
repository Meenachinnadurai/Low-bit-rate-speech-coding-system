# main.py

from utils import load_audio, save_audio
from encoder import encode
from decoder import decode

INPUT_FILE = "../data/input.wav"
OUTPUT_FILE = "../results/output.wav"

def main():
    print("Loading audio...")
    signal, rate = load_audio(INPUT_FILE)

    print("Encoding...")
    encoded = encode(signal)

    print("Decoding...")
    reconstructed = decode(encoded)

    print("Saving output...")
    save_audio(OUTPUT_FILE, reconstructed, rate)

    print("Done! Check results/output.wav")

if __name__ == "__main__":
    main()