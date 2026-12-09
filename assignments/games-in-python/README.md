# 📘 Assignment: Hangman Game

## 🎯 Objective

Build a command-line Hangman game in Python. Practice using strings, loops, conditionals, lists, and user input to manage a simple game.

## 📝 Tasks

### 🛠️	Choose a Secret Word

#### Description
Use the provided list of words in `starter-code.py` to randomly choose a secret word when the game starts.

#### Requirements
Completed program should:

- Select one word at random from the provided `words` list.
- Keep track of the letters the player has guessed.
- Display the secret word as underscores, revealing letters that have been guessed correctly.


### 🛠️	Play a Round of Hangman

#### Description
Let the player guess one letter at a time until they reveal the secret word or use all their allowed incorrect guesses.

#### Requirements
Completed program should:

- Prompt the player for a letter and handle guesses without regard to letter case.
- Reveal correctly guessed letters and keep the current word progress visible after each guess.
- Track incorrect guesses and show how many remain.
- End when the player guesses the word or reaches the maximum number of incorrect guesses.
- Display a clear win or loss message; after a loss, reveal the secret word.
