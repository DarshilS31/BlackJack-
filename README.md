# ♠️ Python Console Blackjack

A robust, text-based implementation of the classic casino game Blackjack, built entirely in Python. This project demonstrates control flow, list manipulation, module importing, and game logic implementation.

## 🎮 Game Overview
The goal is simple: beat the dealer's hand without going over 21.

* **Player vs Dealer:** Play against a computer dealer.
* **ASCII Art:** Visual feedback for winning, losing, and game logos.
* **Infinite Deck:** The game simulates a fresh shuffle every round, preventing card counting.

## 🛠️ Features
* **Smart Ace Logic:** Automatically calculates Aces as 11 or 1 depending on the hand total to prevent busting.
* **Dealer AI:** The dealer follows strict casino rules—hitting until their score is 17 or higher.
* **Error Handling:** Handles invalid user inputs gracefully.
* **Modular Design:** Separates game logic (`main.py`) from visual assets (`ASCIIART.py`).

## 📂 Project Structure
* `main.py`: The core script containing the game loop, card dealing, and score comparison logic.
* `ASCIIART.py`: A separate module containing the ASCII art variables (`logo`, `win`, `lose`, etc.).

## 🚀 How to Run
Prerequisites: You need **Python 3** installed on your machine.
