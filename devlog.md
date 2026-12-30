# 🛠️ Developer Log & Step Tracker

## Phase 1: MVP (Minimum Viable Product)
- [x] Initial game design: Cyberpunk terminal theme.
- [x] Created randomized code generation using `random.randint()`.
- [x] Implemented input validation to reject letters and malformed lengths.
- [x] Built foundational feedback evaluation engine (🟢 Correct, 🟡 Close, 🔴 Miss).
- [x] Added attempt counter with turn limits.

## Phase 2: Difficulty Selection & Dynamic Code Length
- [x] Refactored hardcoded numbers into a `DIFFICULTY_MODES` dictionary.
- [x] Added `choose_difficulty()` menu with input validation.
- [x] Made code generation and feedback algorithms accept dynamic lengths.
- [x] Tested 3 tiers: Script Kiddie (3 digits), Operative (4 digits), Cyber-Psycho (5 digits).

## Phase 3: Career Progression & Replay Loop
- [x] Refactored game into modular functions (`play_single_round()` and `main()`).
- [x] Added persistent `hack_streak` tracker for consecutive wins.
- [x] Added Bounty reward system where difficulties award scaling `$CRED`.
- [x] Implemented contract chaining replay prompt.

## Phase 4: Polish & Mastermind Algorithm
- [x] Integrated retro terminal typewriter and scanning delay animations via `time` and `sys`.
- [x] Upgraded feedback logic to a two-pass Mastermind/Wordle algorithm to prevent duplicate-digit false positives.
- [x] Full project ready for deployment and portfolio showcase.
