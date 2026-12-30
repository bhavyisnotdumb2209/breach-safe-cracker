# 🔒 Breach Protocol: Safe Cracker v4.0

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![Status](https://img.shields.io/badge/Status-Completed-success.svg)

A cyberpunk-themed terminal mini-game built with Python. Hack into encrypted digital vaults, earn crypto bounties, and build your agent reputation before countermeasures sever your connection.

---

## 🎮 Game Features

- **3 Contract Difficulty Tiers:**
  - 🟢 **Script Kiddie (Easy):** 3 digits | 7 attempts | Bounty: $100 CRED
  - 🟡 **Operative (Medium):** 4 digits | 5 attempts | Bounty: $300 CRED
  - 🔴 **Cyber-Psycho (Hard):** 5 digits | 4 attempts | Bounty: $750 CRED
- **Persistent Career Progression:** Track your total balance ($CRED) and your active Win Streak across multiple contracts.
- **Wordle/Mastermind Logic:** Two-pass evaluation algorithm accurately handles duplicate digits without giving false clues.
- **Cyberpunk Terminal Aesthetic:** Custom typewriter text and simulated decryption analysis animations.

---

## 🔍 How Feedback Works

After every override code attempt, the terminal returns a positional security analysis:
- 🟢 `[CORRECT]`: Right digit in the exact right spot.
- 🟡 `[CLOSE]`: Digit exists in the cipher, but at a different position.
- 🔴 `[MISS]`: Digit does not exist in the cipher.

---

## 🚀 How to Play

### In Browser (No Installation)
1. Press the **`.` (period)** key on this repository to open the GitHub Web Editor.
2. Open the terminal and run:
   ```bash
   python safe_cracker.py
