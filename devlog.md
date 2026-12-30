# 🛠️ Developer Log & Step Tracker

## Phase 1: MVP (Minimum Viable Product)
- [x] Initial game design: Cyberpunk terminal theme.
- [x] Created 3-digit randomized code generation using `random.randint()`.
- [x] Implemented input validation to reject letters and non-3-digit inputs.
- [x] Built the feedback evaluation engine (🟢 Correct, 🟡 Close, 🔴 Miss).
- [x] Added attempt tracking with a 5-turn limit.

## Phase 2: Difficulty Selection & Dynamic Code Length
- [x] Refactored hardcoded numbers into a `DIFFICULTY_MODES` dictionary.
- [x] Added `choose_difficulty()` menu with input validation.
- [x] Made `generate_secret_code()` and `get_feedback()` accept dynamic code lengths.
- [x] Tested 3 modes: Script Kiddie (3 digits), Operative (4 digits), Cyber-Psycho (5 digits).

## Phase 3: Career Progression & Replay Loop
- [x] Refactored game into modular functions (`play_single_round()` and `main()`).
- [x] Added persistent `hack_streak` tracker for consecutive wins.
- [x] Added Bounty reward system where each difficulty awards different `$CRED`.
- [x] Implemented replay prompt allowing players to chain contracts together without restarting.

## Phase 4: Polish & Next Steps
- [ ] Add atmospheric cyber-terminal delay effects using Python's `time` module.
- [ ] Fix repeated-digit feedback logic edge case.
