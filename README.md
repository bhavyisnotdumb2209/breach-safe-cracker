🔒 Breach Protocol: Safe Cracker

A cyberpunk-inspired terminal game built using Python, where your mission is simple: break into a secured digital vault before the system locks you out.

The vault is protected by a secret 3-digit code. You'll need to use the clues provided after every guess to figure out the correct combination. But be careful — you only have a limited number of attempts before security shuts everything down!

🎮 How to Play

1. The system randomly generates a secret **3-digit code**, using numbers from 1 to 9.
2. You get **5 attempts** to guess the correct combination.
3. After each guess, the terminal gives you clues to help crack the code:

   - 🟢 **[CORRECT]** – The digit is in the secret code and is in the right position.
   - 🟡 **[CLOSE]** – The digit is part of the code, but it's in the wrong position.
   - 🔴 **[MISS]** – The digit isn't part of the secret code.

Use the clues wisely, figure out the combination, and crack the vault before your attempts run out!
🚀 Running the Game
Make sure Python is installed on your system, then open your terminal, navigate to the folder containing the game, and run:
```bash
python safe_cracker.py
```

**Good luck, hacker. The clock is ticking.**
