# 🔒 Breach Protocol: Safe Cracker

A command line numeric deduction game built in Python. The objective is to decipher a randomly generated passcode within a set number of attempts using positional clues.

## How to Play

1. Select a security clearance tier:
   * Script Kiddie (Easy): 3 digits, 7 attempts, $100 reward
   * Operative (Medium): 4 digits, 5 attempts, $300 reward
   * Cyber-Psycho (Hard): 5 digits, 4 attempts, $750 reward

2. Enter your guess using digits 1 through 9.

3. After each guess, the terminal analyzes your input and returns clues:
   * 🟢 [CORRECT]: The digit is correct and in the right position.
   * 🟡 [CLOSE]: The digit exists in the code, but belongs in a different position.
   * 🔴 [MISS]: The digit does not exist in the code.

4. Win by matching the full sequence before your attempts run out. Consecutive breaches build an active win streak and bank in-game credits.

## Running the Project

### Prerequisites
* Python 3.8 or higher installed.

### Execution
Run the script directly from your terminal:

```bash
python safe_cracker.py
