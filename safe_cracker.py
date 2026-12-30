import random


def generate_secret_code():
    """Generates a list of 3 random digits as strings (1-9)."""
    digits = [str(random.randint(1, 9)) for _ in range(3)]
    return digits


def get_feedback(secret, guess):
    """Compares the guess to the secret code and returns hacker-style clues."""
    feedback = []

    for i in range(3):
        if guess[i] == secret[i]:
            feedback.append("🟢 [CORRECT]")
        elif guess[i] in secret:
            feedback.append("🟡 [CLOSE]")
        else:
            feedback.append("🔴 [MISS]")

    return " ".join(feedback)


def play_game():
    print("=" * 45)
    print("   🔒 BREACH PROTOCOL: SAFE CRACKER v1.0 🔒")
    print("=" * 45)
    print("System encrypted. A 3-digit passcode is required.")
    print("Values range from 1 to 9.")
    print("You have 5 attempts before the alarm triggers.\n")

    secret_code = generate_secret_code()
    attempts_left = 5

    while attempts_left > 0:
        print(f"--- Attempts remaining: {attempts_left} ---")
        guess = input("Enter 3-digit override code: ").strip()

        # Input validation
        if len(guess) != 3 or not guess.isdigit():
            print("⚠️ INVALID INPUT: Code must be exactly 3 numbers.\n")
            continue

        # Check for instant win
        if list(guess) == secret_code:
            print("\n" + "=" * 45)
            print("🔓 ACCESS GRANTED! Vault contents decrypted.")
            print("=" * 45)
            return

        # Give feedback
        clues = get_feedback(secret_code, guess)
        print(f"Decryption analysis: {clues}\n")

        attempts_left -= 1

    # If the player runs out of attempts
    print("=" * 45)
    print("🚨 LOCKDOWN TRIGGERED! Connection severed.")
    print(f"The actual bypass code was: {''.join(secret_code)}")
    print("=" * 45)


# Start the game
if __name__ == "__main__":
    play_game()
