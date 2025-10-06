# Interactive Treasure Hunt - Django Puzzle Game

## Project Description

This is a Django web application that solves three different puzzles based on user input. Users enter a number and a text message, then the application performs calculations and simulations to display puzzle results.

## Features

### 1. Number Puzzle
- Checks if your number is even or odd
- If even: shows the square root
- If odd: shows the cube

### 2. Text Puzzle
- Converts your text into binary code (0s and 1s)
- Counts how many vowels are in your text

### 3. Treasure Hunt
- Simulates a guessing game to find a secret number between 1-100
- Shows each guess attempt with feedback (too high or too low)
- You win if the treasure is found in 5 attempts or less
- You lose if it takes more than 5 attempts

## Example

**Input:**
- Number: 25
- Text: "Treasure"

**Output:**
- Number 25 is odd, its cube is 15625
- Binary: 01010100 01110010 01100101 01100001 01110011 01110101 01110010 01100101
- Vowel Count: 4
- Treasure Hunt: Shows 5 guessing attempts and whether you win or lose

