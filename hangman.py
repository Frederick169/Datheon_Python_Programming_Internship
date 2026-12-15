#!/usr/bin/env python3
"""Hangman, version 3: richer gallows art with colour and a changing face."""

import os
import random
import sys

WORDS = [
    "information", "contact", "business", "services", "people", "health",
    "variable", "email", "products", "system", "database", "policy",
    "copyright", "software", "school", "company", "privacy", "library",
    "framework", "research", "university", "management", "international", "program",
]

# --------------------------------------------------------------------------
# Colour helpers (automatically switched off when output is not a terminal,
# or when the NO_COLOR environment variable is set).
# --------------------------------------------------------------------------
USE_COLOR = sys.stdout.isatty() and "NO_COLOR" not in os.environ
if USE_COLOR and os.name == "nt":
    os.system("")  # lets older Windows consoles understand colour codes

WOOD, ROPE = "33", "37"
FIGURE_COLORS = {"playing": "96", "won": "92", "lost": "91"}
FACES = {"playing": "o.o", "won": "^.^", "lost": "x.x"}


def paint(text, code):
    if USE_COLOR and text.strip():
        return f"\033[{code}m{text}\033[0m"
    return text


# --------------------------------------------------------------------------
# Game logic (no input/print, same as version 2)
# --------------------------------------------------------------------------
class Hangman:
    def __init__(self, word, max_attempts=6):
        self.word = word
        self.max_attempts = max_attempts
        self.guessed = set()

    @property
    def wrong(self):
        return self.guessed - set(self.word)

    @property
    def attempts_left(self):
        return self.max_attempts - len(self.wrong)

    @property
    def masked(self):
        return " ".join(c if c in self.guessed else "_" for c in self.word)

    def is_won(self):
        return set(self.word) <= self.guessed

    def is_lost(self):
        return len(self.wrong) >= self.max_attempts

    def is_over(self):
        return self.is_won() or self.is_lost()

    def guess(self, letter):
        letter = letter.strip().lower()
        if len(letter) != 1 or not letter.isalpha() or not letter.isascii():
            return "invalid"
        if letter in self.guessed:
            return "repeat"
        self.guessed.add(letter)
        return "hit" if letter in self.word else "miss"


# --------------------------------------------------------------------------
# The artwork
# --------------------------------------------------------------------------
def draw_gallows(misses, state="playing"):
    """Return the gallows picture for a given number of misses.

    state: "playing", "won" (smiling, green) or "lost" (dead face, red).
    Every row is built from the same fixed columns, so the picture never
    shifts: a missing body part is replaced by spaces of the same width.
    """
    m = misses
    color = FIGURE_COLORS[state]
    face = FACES[state]

    def fig(text, needed):
        """Show a body part only once `needed` misses have happened."""
        return paint(text if m >= needed else " " * len(text), color)

    def wood(text):
        return paint(text, WOOD)

    def rope(text):
        return paint(text, ROPE)

    post = wood("    |")
    lines = [
        wood("    +" + "=" * 11) + rope("+") + wood("==="),
        post + wood("/") + " " * 10 + rope("|"),
        post + " " * 11 + rope("|"),
        post + " " * 9 + fig(".-+-.", 1),
        post + " " * 9 + fig(f"|{face}|", 1),
        post + " " * 9 + fig("'-+-'" if m >= 2 else "'---'", 1),
        post + " " * 10 + fig("/", 3) + fig("|", 2) + fig("\\", 4),
        post + " " * 9 + fig("/", 3) + " " + fig("|", 2) + " " + fig("\\", 4),
        post + " " * 11 + fig("|", 2),
        post + " " * 10 + fig("/", 5) + " " + fig("\\", 6),
        post + " " * 9 + fig("/", 5) + "   " + fig("\\", 6),
        post,
        wood("  ==+" + "=" * 19),
    ]
    return "\n" + "\n".join(lines)


# --------------------------------------------------------------------------
# Interface
# --------------------------------------------------------------------------
def show(game, state="playing"):
    print(draw_gallows(len(game.wrong), state))
    print()
    print("  Word:  " + paint(game.masked, "1"))
    print()
    wrong = " ".join(sorted(game.wrong)) or "none"
    guessed = " ".join(sorted(game.guessed)) or "none"
    print("  Wrong guesses: " + paint(wrong, "91"))
    print("  All guessed:   " + guessed)
    print(f"  Attempts left: {game.attempts_left}")
    print()


MESSAGES = {
    "invalid": "  Please enter a single letter (a-z).",
    "repeat": "  You already guessed that letter. No penalty - try another.",
    "hit": "  Good guess!",
    "miss": "  Sorry, that letter is not in the word.",
}


def play_round():
    game = Hangman(random.choice(WORDS))
    print(paint("\n=== H A N G M A N ===", "1"))
    print(f"Guess the {len(game.word)}-letter word. "
          f"You can miss {game.max_attempts} times.")

    while not game.is_over():
        show(game)
        try:
            raw = input("Guess a letter: ")
        except (EOFError, KeyboardInterrupt):
            print("\nThanks for playing!")
            raise SystemExit
        print(MESSAGES[game.guess(raw)])

    if game.is_won():
        show(game, "won")
        print(paint(f"  You won! The word was '{game.word}'.", "92"))
    else:
        show(game, "lost")
        print(paint(f"  You lost! The word was '{game.word}'.", "91"))


def main():
    while True:
        play_round()
        try:
            again = input("\nPlay again? (y/n): ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            again = "n"
        if again != "y":
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()
