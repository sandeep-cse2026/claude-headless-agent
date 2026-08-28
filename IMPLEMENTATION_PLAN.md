# Implementation Plan - CHA-3

**Goal:** Add a simple `hello` function to `utils.py` and verify it works.

**Context:** Test issue (CHA-3) for verifying duplicate fix and ADF formatting.
The trigger request is: "please add a simple hello function to utils.py and verify formatting".

**Steps:**
1. Add a `hello(name="world")` function to `utils.py` that returns a greeting string.
2. Run a quick Python sanity check to confirm the function returns the expected string.
3. Commit the change referencing CHA-3.

**Files to change:** `utils.py` (add `hello` function); `IMPLEMENTATION_PLAN.md` (this file).

**Risks/Tests:** No existing test suite in repo. Verification via `python -c` import
and direct call to `hello()`. Risk is minimal: additive change only.
