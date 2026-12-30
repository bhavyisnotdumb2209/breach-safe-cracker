import random
import sys
import time

DIFFICULTY_MODES = {
    "1": {"name": "Script Kiddie (Easy)", "digits": 3, "attempts": 7, "reward": 100},
    "2": {"name": "Operative (Medium)", "digits": 4, "attempts": 5, "reward": 300},
    "3": {"name": "Cyber-Psycho (Hard)", "digits": 5, "attempts": 4, "reward": 750},
}


def typewriter(text, delay=0.015):
    """Prints text with a retro terminal typewriter effect."""
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()


def simulate_decryption():
    """Renders a simulated terminal scanning animation."""
    sys.stdout.write("  [ANALYZING CIPHER]")
    for _ in range(3):
        time.sleep(0.25)
        sys.stdout.write(".")
        sys.stdout.flush()
    time.sleep(0.2)
    print("\n")


def choose_difficulty():
    """Prompts the player to select a contract difficulty tier."""
    print("\nSelect target security clearance:")
    for key, mode in DIFFICULTY_MODES.items():
        print(f"  [{key}] {mode['name']} -> {mode['digits']} Digits | {mode['attempts']} Attempts | Bounty: ${mode['reward']} CRED")

    while True:
        choice = input("\nEnter contract tier [1-3]: ").strip()
        if choice in DIFFICULTY_MODES:
            return DIFFICULTY_MODES[choice]
        print("⚠️ Invalid contract tier. Select 1, 2, or 3.")


def generate_secret_code(length):
    """Generates a random combination of numeric strings (1-9)."""
    return [str(random.randint(1, 9)) for _ in range(length)]


def get_feedback(secret, guess, length):
    """
    Two-pass evaluation algorithm (Wordle / Mastermind logic).
    Correctly accounts for duplicate numbers without false positives.
    """
    feedback = [""] * length
    secret_counts = {}

    # Count frequencies of each digit in the secret code
    for digit in secret:
        secret_counts[digit] = secret_counts.get(digit, 0) + 1

    # Pass 1: Identify exact matches (🟢 CORRECT)
    for i in range(length):
        if guess[i] == secret[i]:
            feedback[i] = "🟢 [CORRECT]"
            secret_counts[guess[i]] -= 1

    # Pass 2: Identify misplaced digits (🟡 CLOSE) or misses (🔴 MISS)
    for i in range(length):
        if feedback[i] == "":  # Position not yet resolved
            digit = guess[i]
            if secret_counts.get(digit, 0) > 0:
                feedback[i] = "🟡 [CLOSE]"
                secret_counts[digit] -= 1
            else:
                feedback[i] = "🔴 [MISS]"

    return " ".join(feedback)


def play_single_round():
    """Runs a single contract attempt."""
    config = choose_difficulty()
    code_length = config["digits"]
    attempts_left = config["attempts"]
    reward = config["reward"]

    secret_code = generate_secret_code(code_length)

    print("\n" + "=" * 50)
    typewriter(f"ESTABLISHING CONNECTION -> {config['name'].upper()}...")
    print(f"Bounty: ${reward} CRED | Digits: {code_length} (values 1-9)")
    print(f"Defenses activate after {attempts_left} failed attempts.")
    print("=" * 50 + "\n")

    while attempts_left > 0:
        print(f"--- Attempts remaining: {attempts_left} ---")
        guess = input(f"Enter {code_length}-digit override code: ").strip()

        if len(guess) != code_length or not guess.isdigit():
            print(f"⚠️ MALFORMED INPUT: Must be exactly {code_length} digits (numbers only).\n")
            continue

        # Instant Win
        if list(guess) == secret_code:
            simulate_decryption()
            print("=" * 50)
            typewriter("🔓 ACCESS GRANTED! Vault contents decrypted.")
            typewriter(f"💰 Bounty transferred to secure account: +${reward} CRED")
            print("=" * 50)
            return True, reward

        # Analyze Guess
        simulate_decryption()
        clues = get_feedback(secret_code, guess, code_length)
        print(f"Decryption analysis: {clues}\n")
        attempts_left -= 1

    # Lockdown Screen
    print("=" * 50)
    typewriter("🚨 LOCKDOWN TRIGGERED! Connection severed by host system.")
    typewriter(f"Bypass cipher was: {''.join(secret_code)}")
    print("=" * 50)
    return False, 0


def main():
    """Master game loop managing session state, streak, and credits."""
    print("=" * 50)
    typewriter("   🔒 BREACH PROTOCOL: CAREER TERMINAL v4.0 🔒")
    print("=" * 50)

    total_credits = 0
    hack_streak = 0

    while True:
        print(f"\n[AGENT PROFILE] Balance: ${total_credits} CRED | Win Streak: {hack_streak}")

        success, credits_won = play_single_round()

        if success:
            total_credits += credits_won
            hack_streak += 1
            print(f"\n🔥 STREAK MULTIPLIER: {hack_streak} consecutive breaches!")
        else:
            hack_streak = 0
            print("\n💀 STREAK TERMINATED: Connection was compromised.")

        play_again = input("\nAccept next contract? (y/n): ").strip().lower()
        if play_again not in ("y", "yes"):
            print("\n" + "=" * 50)
            typewriter("DISCONNECTING FROM MAINFRAME...")
            print(f"Career Earnings: ${total_credits} CRED | Peak Streak: {hack_streak}")
            typewriter("SESSION TERMINATED. Goodbye, agent.")
            print("=" * 50)
            break


if __name__ == "__main__":
    main()
