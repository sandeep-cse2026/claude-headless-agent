# Implementation Plan - CHA-2

**Goal:** Fix crash bugs in utils.py and add a number guessing game in main.py.

**Context:** The ticket asks to review utils.py for crash-causing bugs and fix them, plus create a main.py with a number guessing game using binary search (higher/lower feedback).

**Steps:**
1. Fix `calculate_average` to handle empty lists (avoids ZeroDivisionError).
2. Fix `get_user_name` to handle missing/non-dict inputs (avoids AttributeError/KeyError).
3. Create `main.py` with a number guessing game using binary search algorithm that uses higher/lower feedback.
4. Add basic input validation for non-numeric guesses.
5. Verify both files run without crashes.

**Files to change:** `utils.py` (bug fixes), `main.py` (new file)

**Risks/Tests:** Smoke-test calculate_average with [], get_user_name with missing name, and run main.py to confirm game loop works end-to-end.
