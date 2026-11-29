import random

KEYS = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
MODES = ["Major", "Minor"]
STARTERS = ["Synths", "Vocals", "Drums", "Bass"]

MIN_BPM = 120
MAX_BPM = 200

while True:
    user_input = input("Any key to roll or 'q' to to quit: ")

    if user_input.lower() == "q":
        print("Goodbye")
        break

    print(f"BPM: {random.randint(MIN_BPM, MAX_BPM)}")
    print(f"Key: {random.choice(KEYS)}")
    print(f"Mode: {random.choice(MODES)}")
    print(f"Start with: {random.choice(STARTERS)}")
