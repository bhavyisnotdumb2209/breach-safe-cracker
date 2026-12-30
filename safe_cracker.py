import random

# Difficulty configuration: (code_length, max_attempts, name)
DIFFICULTY_MODES = {
    "1": {"name": "Script Kiddie (Easy)", "digits": 3, "attempts": 7},
    "2": {"name": "Operative (Medium)", "digits": 4, "attempts": 5},
    "3": {"name": "Cyber-Psycho (Hard)", "digits": 5, "attempts": 4},
}


def choose_difficulty():
    """Prompts the player to select a difficulty mode and validates the choice."""
    print("Select security clearance target:")
    for key, mode in DIFFICULTY_MODES.items():
        print(f"  [{key}] {mode['name']} -> {mode['digits']} Digits | {mode['attempts']} Attempts")

    while True:
        choice = input("\nEnter difficulty level [1-3]: ").strip()
        if choice in DIFFICULTY_MODES:
            return DIFFICULTY_MODES[choice]
        print("⚠️ Invalid choice. Select 1, 2, or 3.")


def generate_secret_code(length):
    """Generates a list of random digits (1-9) matching the required length."""
    return [str(random.randint(1, 9)) for _ in range(length)]


def get_feedback(secret, guess, length):
    """Analyzes the guess against the secret code and returns positional feedback."""
    feedback = []

    for i in range(length):
        if guess[i] == secret[i]:
            feedback.append("🟢 [CORRECT]")
        elif guess[i] in secret:
            feedback.append("🟡 [CLOSE]")
        else:
            feedback.append("🔴 [MISS]")

    return " ".join(feedback)


def play_game():
    print("=" * 50)
    print("   🔒 BREACH PROTOCOL: SAFE CRACKER v2.0 🔒")
    print("=" * 50)

    # 1. Setup difficulty
    config = choose_difficulty()
    code_length = config["digits"]
    attempts_left = config["attempts"]

    secret_code = generate_secret_code(code_length)

    print("\n" + "=" * 50)
    print(f"Targeting: {config['name'].upper()}")
    print(f"Passcode Length: {code_length} digits (values 1-9)")
    print(f"Countermeasures trigger after {attempts_left} failed attempts.")
    print("=" * 50 + "\n")

    # 2. Main Game Loop
    while attempts_left > 0:
        print(f"--- Attempts remaining: {attempts_left} ---")
        guess = input(f"Enter {code_length}-digit override code: ").strip()

        # Dynamic input validation based on chosen length
        if len(guess) != code_length or not guess.isdigit():
            print(f"⚠️ INVALID INPUT: Code must be exactly {code_length} digits (numbers only).\n")
            continue

        # Check for instant win
        if list(guess) == secret_code:
            print("\n" + "=" * 50)
            print("🔓 ACCESS GRANTED! Vault contents decrypted.")
            print(f"Cracked code: {''.join(secret_code)}")
            print("=" * 50)
            return

        # Give feedback
        clues = get_feedback(secret_code, guess, code_length)
        print(f"Decryption analysis: {clues}\n")

        attempts_left -= 1

    # Lockdown triggered if attempts reach 0
    print("=" * 50)
    print("🚨 LOCKDOWN TRIGGERED! Connection severed.")
    print(f"The actual bypass code was: {''.join(secret_code)}")
    print("=" * 50)


# Run the game
if __name__ == "__main__":
    play_game()
