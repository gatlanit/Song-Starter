import random
import argparse

# Vars
KEYS = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
MODES = ["Major", "Minor"]
STARTERS = ["Synths", "Vocals", "Drums", "Bass"]

MIN_BPM = 120
MAX_BPM = 200

# User CLI Flags
parser = argparse.ArgumentParser(
    description="Generate random musical paramaters with adjustable CLI BPM range."
)
parser.add_argument(
    "--min-bpm",
    type=int,
    default=MIN_BPM,
    help=f"Min BPM (default: {MIN_BPM})",
)
parser.add_argument(
    "--max-bpm",
    type=int,
    default=MAX_BPM,
    help=f"Max BPM (default: {MAX_BPM})",
)

args = parser.parse_args()

# ensure user args are valid BPM (postive, non-zero, and min <= max).
if args.min_bpm <= 0 or args.max_bpm <= 0:
    parser.error("BPM values must be positive integers.")
if args.min_bpm > args.max_bpm:
    parser.error("--min-bpm cannot be greater than --max-bpm.")

# Main loop
while True:
    user_input = input("Press any key to roll or 'q' to to quit: ")

    if user_input.lower() == "q":
        print("Goodbye")
        break

    print(f"BPM: {random.randint(args.min_bpm, args.max_bpm)}")
    print(f"Key: {random.choice(KEYS)}")
    print(f"Mode: {random.choice(MODES)}")
    print(f"Start with: {random.choice(STARTERS)}")
