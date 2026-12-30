import random

DIFFICULTY_MODES = {
    "1": {"name": "Script Kiddie (Easy)", "digits": 3, "attempts": 7, "reward": 100},
    "2": {"name": "Operative (Medium)", "digits": 4, "attempts": 5, "reward": 300},
    "3": {"name": "Cyber-Psycho (Hard)", "digits": 5, "attempts": 4, "reward": 750},
}


def choose_difficulty():
    """Prompts the player to select a difficulty level and validates the choice."""
    print("\nSelect target security clearance:")
    for key, mode in DIFFICULTY_MODES.items():
        print(f"  [{key}] {mode['name']} -> {mode['digits']} Digits | {mode['attempts']} Attempts | Bounty: ${mode['reward']} CRED")

    while True:
        choice = input("\nEnter contract tier [1-3]: ").strip()
        if choice in DIFFICULTY_MODES:
            return DIFFICULTY_MODES[choice]
        print("⚠️ Invalid contract. Select 1, 2, or 3.")


def generate_secret_code(length):
    """Generates a secret combination of numbers as strings (1-9)."""
    return [str(random.randint(1, 9)) for _ in range(length)]


def get_feedback(secret, guess, length):
    """Evaluates the guess against the secret code."""
    feedback = []

    for i in range(length):
        if guess[i] == secret[i]:
            feedback.append("🟢 [CORRECT]")
        elif guess[i] in secret:
            feedback.append("🟡 [CLOSE]")
        else:
            feedback.append("🔴 [MISS]")

    return " ".join(feedback)


def play_single_round():
    """Plays one round of safe cracking. Returns (won: bool, credits_earned: int)."""
    config = choose_difficulty()
    code_length = config["digits"]
    attempts_left = config["attempts"]
    reward = config["reward"]

    secret_code = generate_secret_code(code_length)

    print("\n" + "=" * 50)
    print(f"TARGET: {config['name'].upper()}")
    print(f"Bounty: ${reward} CRED | Digits: {code_length} (values 1-9)")
    print(f"Lockdown triggers after {attempts_left} failed attempts.")
    print("=" * 50 + "\n")

    while attempts_left > 0:
        print(f"--- Attempts remaining: {attempts_left} ---")
        guess = input(f"Enter {code_length}-digit code: ").strip()

        if len(guess) != code_length or not guess.isdigit():
            print(f"⚠️ INVALID INPUT: Must be exactly {code_length} digits (numbers only).\n")
            continue

        # Player cracked the safe!
        if list(guess) == secret_code:
            print("\n" + "=" * 50)
            print("🔓 ACCESS GRANTED! Vault contents transferred.")
            print(f"Bounty acquired: +${reward} CRED")
            print("=" * 50)
            return True, reward

        clues = get_feedback(secret_code, guess, code_length)
        print(f"Decryption analysis: {clues}\n")
        attempts_left -= 1

    # Safe lockdown
    print("\n" + "=" * 50)
    print("🚨 LOCKDOWN TRIGGERED! Connection traced.")
    print(f"The actual bypass code was: {''.join(secret_code)}")
    print("=" * 50)
    return False, 0


def main():
    """Master game loop managing streak, credits, and session replay."""
    print("=" * 50)
    print("   🔒 BREACH PROTOCOL: CAREER MODE v3.0 🔒")
    print("=" * 50)

    total_credits = 0
    hack_streak = 0

    while True:
        print(f"\n[AGENT PROFILE] Balance: ${total_credits} CRED | Win Streak: {hack_streak}")

        # Play a round
        success, credits_won = play_single_round()

        if success:
            total_credits += credits_won
            hack_streak += 1
            print(f"🔥 STREAK INCREASED: {hack_streak} consecutive breaches!")
        else:
            hack_streak = 0
            print("💀 STREAK RESET: Trace detected.")

        # Replay prompt
        play_again = input("\nAccept another contract? (y/n): ").strip().lower()
        if play_again not in ("y", "yes"):
            print("\n" + "=" * 50)
            print("LOGOUT INITIATED.")
            print(f"Final Career Stats -> Balance: ${total_credits} CRED | Win Streak: {hack_streak}")
            print("=" * 50)
            break


if __name__ == "__main__":
    main()
