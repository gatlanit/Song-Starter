# Song-Starter

A Python CLI tool to generate random music parameters to help musicians create a base from.

## The Problem

- When starting a song, having too many options and no inspiration can cause writer's block within artists. Song-starter takes the first step for musicians to be able to compose songs using the parameters as a base.

## How It Works

- The program enters a loop where the user rolls for musical parameters. The user can do this as many times as they want, randomizing the key, mode, bpm, and starting instrument. The user may also enter two optional CLI flags to customize the random BPM range for more control over the rolls.

## MVP Scope

- Random BPM Generator (120-200)
- Randomly pick between a list of keys and modes.
- Selects a instrument or source of sound to start with
- Ability to re-roll parameters

<img width="481" height="532" alt="song-starter_system-diagram drawio" src="https://github.com/user-attachments/assets/4757109d-9352-4ec2-bac3-5a94d9377434" />

## Setup & Usage

1. Clone the repository:

```bash
   git clone https://github.com/gatlanit/Song-Starter.git
   cd Song-Starter
```

2. Run the program:

```bash
   python3 src/main.py
```

or

```bash
   python3 src/main.py --min-bpm 120 --max-bpm 160
```

## Example Usage

```
Any key to roll or 'q' to quit:
BPM: 154
Key: E
Mode: Minor
Start with: Drums
Any key to roll or 'q' to quit: q
Goodbye
```

## Roadmap

- [x] CLI arguments to customize randomization paramaters (i.e BPM: 120-140 instead of default ranges)
- [ ] Filter by genre
- [ ] Image to MIDI - Upload an image you are inspired by, parse colors with ```numpy``` to map colors from color wheel to circle of fifths, and generate MIDI to use in music programs (Maybe using```Mido``` or ```pretty_midi``` python module)

## Tech Stack

- Language: Python 3
- Libraries: ```random```, ```argparse```
- Data Structures: Python lists

## Eisenhower Matrix

|  | Urgent | Not Urgent |
| :---- | :---- | :---- |
|  **Important** | **Do \- (Your MVP)** Random BPM generator Random Key+Mode Random starting sound source  Random basic Re-roll parameters | **Schedule \- (For V2.0+)**  Image-to-MIDI Audio Preview Genre Filtering CLI Arguments to customize randomization WebUI (Web frontend) |
| **Not Important** | **Delegate \- (Use a library)**  Random number generation (use Python’s random) CLI formatted outputs: (just use f-strings) Data structures: (use Python lists) | **Delete \- (Cut it)**  Entire VST Plugin  Accounts  AI for randomization |
