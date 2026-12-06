## Datheon Python Programming Internship

Source code for my Python Programming Internship at Datheon.

## Project: Hangman

A terminal-based Hangman game written in Python. Guess the hidden, word one letter at a time, before the gallows is complete.

### Features

- ASCII gallows art that updates with each wrong guess
- Tracks every letter you've guessed, and which ones were wrong
- Guessing the same letter twice never costs an attempt
- Input checking: only single letters (a-z) are accepted, upper or lower case
- Play again without restarting the program
- Detailed gallows artwork that builds up with each wrong guess
- Colored output, with a face that changes: `o.o` while playing, `x.x` on a loss, `^.^` on a win

### Requirements

- Python 3 (no extra packages needed)
- A terminal with Unicode support (Windows Terminal, macOS Terminal and most Linux terminals work)

### How to run

```bash
python3 hangman.py
```

On Windows you may need to use `py hangman.py` instead.

On Linux and macOS you can also make the file executable and run it directly:

```bash
chmod +x hangman.py
./hangman.py
```

### How to play

1. The game picks a random word and shows it as underscores.
2. Type one letter and press Enter.
3. A correct letter is revealed everywhere it appears in the word.
4. A wrong letter adds a part to the hanged figure. You can miss 6 times before you lose.
5. Win by revealing every letter before the drawing is complete.

Press `Ctrl+C` at any time to quit.

### Project structure

```
hangman/
├── hangman.py   # the game
└── README.md    # this file
```
