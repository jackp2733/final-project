# Flashcard Trainer

This program is a command line flashcard trainer that adapts to the user’s performance. It shows flashcards and prioritizes the ones the user gets wrong more often.

# How to run

1. Make sure Python 3 is installed
2. Run the program:

python -m src.flashcards.main

3. Enter a flashcard file when prompted

# Data Structures Used

- Priority Queue (heapq): used to prioritize flashcards that are missed more often
- Hash Table (dictionary): used to track how many times each flashcard is missed

# What works

- Loads flashcards from a file
- Tracks incorrect answers
- Prioritizes harder flashcards

# What doesn't

- Does not save progress after program ends
- Basic input format only

# AI Use

I used ChatGPT to help debug parts of the implementation that i couldn't figure out.