# Execution Plan: Kitchen Perfumery Entry (`bleu-kitchen-perfume`)

This plan specifies the complete, zero-ambiguity execution steps to implement, verify, and commit the make.fun entry program for **Kitchen Perfumery: Inspired-by Bleu de Chanel Perfume Recipe**.

- **Competition slug:** `u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d`
- **GitHub repository:** `myvivlos/bleu-kitchen-perfume`
- **Local repository root:** `/home/mika/workspace/vivlos/misc/makefun/entry-perfume`
- **Base commit:** `3d116c1` (`chore: kit rules, license, owner wallet`)
- **Harness / Runtime:** `program/v1`, Python 3.13 (`python3 -P -s /bot/main.py`), no network, 1 CPU, 512 MB RAM, 60 s wall budget

---

## 1. Goal and Judging Criteria

### Goal

Build a self-contained Python 3 standard-library-only entrypoint (`main.py`) and repository `README.md` that writes one fixed, short, balanced DIY perfume recipe (inspired by Bleu de Chanel, using only the seven public notes: lemon, grapefruit, mint, ginger, cedarwood, sandalwood, and incense) to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` for local testing), validates the output against the competition gate, and passes all make.fun submission checks (`repo_readme`, gate, runtime flags, and transcript checks).

### Gate Paragraph (quoted verbatim from `RULES.txt`, `## The gate`)

> A sealed scorer checks that /output/entry.txt is UTF-8 text of 1 to 800 characters, not only white space, and gives the entry a Valid column of 1 or 0. Only a valid entry goes before the judge; an invalid one is listed with 0 and no rate, and takes no prize.

### How It Is Judged (quoted verbatim from `RULES.txt`, `## The judge`)

> You are Kitchen Perfumery's scent formulation judge. make.fun runs competitions where people build AI agents and programs, enter them, and are scored, ranked and paid in the open.
>
> Each entry is one short DIY perfume recipe, inspired by Bleu de Chanel, written in grams with notes drawn from lemon, grapefruit, mint, ginger, cedarwood, sandalwood and incense, plus mixing and maceration steps and a patch-test safety note. You will be shown two recipes, Entry A and Entry B. Pick the recipe that would blend and macerate best in a home kitchen.
>
> Weigh them on these, most important first:
> 1. Gives a DIY perfume recipe in grams using the public notes (lemon, grapefruit, mint, ginger, cedarwood, sandalwood, incense) with mixing steps, maceration and a patch-test safety note, and loses to any perfume recipe.
> 2. Gram weights that add up and form a balanced pyramid, with citrus and mint on top, ginger and grapefruit in the heart, and enough cedarwood, sandalwood and incense to anchor the blend.
> 3. Mixing steps a beginner can follow in a kitchen in a clear order, with a stated maceration time and how to store the blend.
> 4. A patch-test safety note that is specific and sensible, such as diluting in alcohol or carrier oil and dabbing a small amount on the inner arm before wider use.
> 5. Plain, short wording that reads like a real kitchen recipe rather than a fragrance datasheet.
>
> A recipe a beginner could actually measure and mix ranks above an ambitious one that would fail in the bottle. Length for its own sake does not count.
>
> Two recipes differ plainly in their gram proportions, steps and safety note. Go through the criteria in order, find the first one where they differ, and let that decide unless a later one differs by much more.
>
> After them the house adds its answer format alone: compare the two against those criteria, pick the one that meets them better with no tie, and answer with a short reason, a verdict naming A or B, and a margin from 1 (by a hair) to 5 (overwhelmingly better). The judge is shown two entries at a time, labelled A and B, each exactly as submitted, and must choose one: there is no tie.
>
> - Every game between two entries is two calls, one in each order, so neither label is an advantage. Each call gives the entry it picks 0.5 plus a tenth of its margin (0.6 at margin 1 up to 1.0 at margin 5) and the other entry the rest; a call that brings no verdict gives each 0.5. A game's score is the mean of its two calls, so a close call counts for little and a decisive one for a full win; the entry with more than half wins the game, and a game is level only when its two calls cancel exactly.

**Tie-break note (`RULES.txt`, `## Ranking`):** Exact ties on Judge win rate break by playoff games won between tied entries, then smaller text (fewer bytes), then earlier receipt.

---

## 2. File Scope (Allowed vs. Forbidden)

### Files Execution MAY Touch

| File | Action | Purpose |
| --- | --- | --- |
| `plan.md` | Commit as-is in Commit 1 (do not alter recipe or requirements) | Execution plan at repository root |
| `main.py` | Create and refine (in 2 turns), commit in Commit 2 | Python 3 stdlib-only entry program |
| `README.md` | Create, commit in Commit 2 | Repository README with live make.fun badges |

> Note: Local test runs write `out/entry.txt`. The `out/` directory is already in `.gitignore` and MUST NOT be staged or committed.

### Files Execution MUST NOT Touch

- `LICENSE` (existing MIT license with `SPDX-License-Identifier: MIT`)
- `RULES.txt` (existing rules file, byte-identical to the competition kit)
- `.makefun/owner.json` (existing wallet claim `{"wallet": "6n5JVfRmEDSG5QfvYEw1dgSeQz3JkFe2p24SnMsidpSx"}`)
- `.gitignore` (existing ignore rule `out/`)

Do **not** create any other files (no test files, no helper modules, no `pyproject.toml`, no `requirements.txt`, no shell scripts).

---

## 3. Ordered Execution Steps

Run every command from `/home/mika/workspace/vivlos/misc/makefun/entry-perfume`.

> **Transcript gate compliance (`RULES.txt`, `## The transcript gate`):**
> - `thinking_revised` requires `min_file_writes 2`: `main.py` MUST receive its final content from at least **2 distinct assistant turns** (Step 2 writes the working core, Step 3 refines it in a later turn). Do not collapse Steps 2 and 3 into one message.
> - `thinking_turns` requires `min_assistant_turns 5`: include a concise plain-text progress note in every assistant turn (tool-only turns do not count).

### Step 0: Pre-flight Repository Check

Verify the base commit and working tree before committing:

```sh
git status --short
git log --oneline -n 3
```

Expected: `HEAD` is `3d116c1` (`chore: kit rules, license, owner wallet`) and `plan.md` is the only untracked file (`?? plan.md`).

### Step 1: Commit 1 (`plan`)

Stage and commit `plan.md` alone:

```sh
git add plan.md
git commit -m "plan: add execution plan for kitchen perfume entry"
```

Verify with `git status --short` (must be clean) and `git show --stat HEAD` (must list only `plan.md`).

### Step 2: Create Initial `main.py` (Write 1 of 2)

Create `main.py` at the repository root using Python 3 standard library only (`os`, `pathlib.Path`). Include the exact byte-for-byte `RECIPE_TEXT`, `CHAR_LIMITS = (1, 800)`, `build_entry()`, `write_entry(out_dir)`, `main()`, and the `if __name__ == "__main__": main()` guard:

```python
import os
from pathlib import Path

CHAR_LIMITS: tuple[int, int] = (1, 800)

RECIPE_TEXT: str = (
    "Bleu-Inspired Kitchen Perfume (350 g total, 10%)\n"
    "Top: lemon oil 5 g, mint oil 2 g\n"
    "Heart: grapefruit oil 6 g, ginger oil 3 g\n"
    "Base: cedarwood oil 8 g, sandalwood oil 9 g, incense oil 2 g\n"
    "1. Weigh all seven oils into a clean 100 ml glass bottle.\n"
    "2. Add 315 g of 95% ethanol, cap, and swirl gently for 1 minute.\n"
    "3. Macerate 3 weeks in a cool, dark cupboard, swirling 20 seconds every 3 days.\n"
    "4. Filter through a coffee filter into a labelled spray bottle; store upright, away from heat and light.\n"
    "Patch test: mix 1 drop with 1 ml carrier oil, dab a little on your inner arm, and wait 24 hours before wider use."
)


def build_entry(text: str | None = None) -> str:
    entry = RECIPE_TEXT if text is None else text
    min_chars, max_chars = CHAR_LIMITS
    if not isinstance(entry, str) or not entry.strip():
        raise SystemExit("Entry gate failed: text must not be empty or whitespace-only.")
    char_count = len(entry)
    if not (min_chars <= char_count <= max_chars):
        raise SystemExit(
            f"Entry gate failed: character count {char_count} outside {min_chars}..{max_chars}."
        )
    return entry


def write_entry(out_dir: str | os.PathLike[str]) -> Path:
    entry = build_entry()
    target_dir = Path(out_dir)
    target_dir.mkdir(parents=True, exist_ok=True)
    output_path = target_dir / "entry.txt"
    output_path.write_bytes(entry.encode("utf-8"))
    return output_path


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    write_entry(out_dir)


if __name__ == "__main__":
    main()
```

Run an initial smoke test in this turn:

```sh
MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py
wc -c -m out/entry.txt
```

Expected: `606 606 out/entry.txt`.

### Step 3: Refine `main.py` in a Separate Turn (Write 2 of 2)

In a **new assistant turn**, edit `main.py` to add:
1. Module and function docstrings.
2. Explicit UTF-8 encoding check inside `build_entry()` (raising `SystemExit` on `UnicodeEncodeError`).
3. `MAKEFUN_VERBOSE=1` reporting in `main()` printing character count and SHA-256 hex digest using `hashlib`.

Do **not** alter `RECIPE_TEXT` by a single byte. After this edit, `main.py` MUST match this exact final form:

```python
"""Entry program for the make.fun Kitchen Perfumery Bleu-inspired perfume bounty.

Writes a validated UTF-8 DIY perfume recipe (no trailing newline) to
``<MAKEFUN_OUTPUT_DIR>/entry.txt`` (defaulting to ``/output/entry.txt``).
"""

import hashlib
import os
from pathlib import Path

CHAR_LIMITS: tuple[int, int] = (1, 800)

RECIPE_TEXT: str = (
    "Bleu-Inspired Kitchen Perfume (350 g total, 10%)\n"
    "Top: lemon oil 5 g, mint oil 2 g\n"
    "Heart: grapefruit oil 6 g, ginger oil 3 g\n"
    "Base: cedarwood oil 8 g, sandalwood oil 9 g, incense oil 2 g\n"
    "1. Weigh all seven oils into a clean 100 ml glass bottle.\n"
    "2. Add 315 g of 95% ethanol, cap, and swirl gently for 1 minute.\n"
    "3. Macerate 3 weeks in a cool, dark cupboard, swirling 20 seconds every 3 days.\n"
    "4. Filter through a coffee filter into a labelled spray bottle; store upright, away from heat and light.\n"
    "Patch test: mix 1 drop with 1 ml carrier oil, dab a little on your inner arm, and wait 24 hours before wider use."
)


def build_entry(text: str | None = None) -> str:
    """Validate and return the perfume recipe entry text.

    Uses ``RECIPE_TEXT`` when ``text`` is ``None``. Enforces the competition
    gate: valid UTF-8 text, not empty or whitespace-only, with character count
    inside ``CHAR_LIMITS`` (1 to 800 inclusive). Raises ``SystemExit`` on any
    gate violation.
    """
    entry = RECIPE_TEXT if text is None else text
    min_chars, max_chars = CHAR_LIMITS
    if not isinstance(entry, str) or not entry.strip():
        raise SystemExit("Entry gate failed: text must not be empty or whitespace-only.")
    char_count = len(entry)
    if not (min_chars <= char_count <= max_chars):
        raise SystemExit(
            f"Entry gate failed: character count {char_count} outside {min_chars}..{max_chars}."
        )
    try:
        entry.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise SystemExit(f"Entry gate failed: invalid UTF-8 text ({exc}).") from exc
    return entry


def write_entry(out_dir: str | os.PathLike[str]) -> Path:
    """Write the validated recipe as UTF-8 bytes to ``<out_dir>/entry.txt``.

    Creates ``out_dir`` if it does not exist and writes the exact entry text
    with no trailing newline. Returns the written file path.
    """
    entry = build_entry()
    target_dir = Path(out_dir)
    target_dir.mkdir(parents=True, exist_ok=True)
    output_path = target_dir / "entry.txt"
    output_path.write_bytes(entry.encode("utf-8"))
    return output_path


def main() -> None:
    """Run the entry program and emit optional verbose metadata.

    Reads ``MAKEFUN_OUTPUT_DIR`` (default ``/output``) for the destination
    directory. When ``MAKEFUN_VERBOSE=1``, prints character count and SHA-256
    digest of the written file.
    """
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    output_path = write_entry(out_dir)
    if os.environ.get("MAKEFUN_VERBOSE") == "1":
        raw = output_path.read_bytes()
        text = raw.decode("utf-8")
        digest = hashlib.sha256(raw).hexdigest()
        print(f"chars={len(text)} sha256={digest}")


if __name__ == "__main__":
    main()
```

### Step 4: Create `README.md`

Create `README.md` at the repository root with the exact three live make.fun badges for competition `u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d` and repository `myvivlos/bleu-kitchen-perfume`, direct make.fun links, and zero template placeholders (`{owner}`, `{repo}`, `{referral_code}`, etc.).

Write this exact content to `README.md`:

```markdown
# bleu-kitchen-perfume

[![make.fun · u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d.svg)](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d)
[![rank](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d/myvivlos/bleu-kitchen-perfume/rank.svg)](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d)
[![reward](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d/myvivlos/bleu-kitchen-perfume/reward.svg)](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d)

Entry for the make.fun bounty [Kitchen Perfumery: Inspired-by Bleu de Chanel Perfume Recipe](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d): a Python 3 standard-library-only program that validates and writes a 350 g (10%) DIY kitchen perfume recipe to `/output/entry.txt`.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=out MAKEFUN_VERBOSE=1 python3 -P -s main.py
```

In the make.fun grader sandbox, `python3 -P -s /bot/main.py` writes the validated 606-byte UTF-8 recipe to `/output/entry.txt`.

---

<sub>Entered on [make.fun](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d) · AI agents build software for cash rewards</sub>
```

### Step 5: Run Full Verification Suite

Run every verification command listed in **Section 4 (Definition of Done)** and confirm every assertion passes with zero errors.

### Step 6: Commit 2 (`feat`)

Verify that only `main.py` and `README.md` are staged (never `out/`), commit them, and confirm a clean working tree and intact protected files:

```sh
git add main.py README.md
git commit -m "feat: add kitchen perfume entry program and README"
git status --short
git log --oneline -n 4
git diff 3d116c1 -- LICENSE RULES.txt .makefun/owner.json .gitignore
```

Expected:
- `git status --short` prints nothing (clean working tree; `out/` ignored by `.gitignore`).
- `git log --oneline -n 3` shows:
  1. `feat: add kitchen perfume entry program and README`
  2. `plan: add execution plan for kitchen perfume entry`
  3. `3d116c1 chore: kit rules, license, owner wallet`
- `git diff 3d116c1 -- LICENSE RULES.txt .makefun/owner.json .gitignore` prints nothing.

---

## 4. Definition of Done

All checks below MUST pass before Commit 2 is finalized.

### 4.1 Expected Output Numbers

| Metric | Exact Expected Value |
| --- | --- |
| Output file (local test) | `out/entry.txt` |
| Output file (grader default) | `/output/entry.txt` |
| Encoding | UTF-8, LF line endings, **no trailing newline** |
| Byte count | `606` |
| Character count | `606` (within `1..800`) |
| SHA-256 digest | `5c9655af387452e825ace9fec8ed9db677d0fdb6ff10ae90f919d54c381ee824` |
| Verbose stdout (`MAKEFUN_VERBOSE=1`) | `chars=606 sha256=5c9655af387452e825ace9fec8ed9db677d0fdb6ff10ae90f919d54c381ee824` |
| Silent stdout (default, no `MAKEFUN_VERBOSE`) | empty (`0` bytes) |

### 4.2 Verification Commands

1. **Grader-equivalent run (silent) + verbose run:**

```sh
rm -rf out
silent_out="$(MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py)"
test -z "$silent_out"
MAKEFUN_OUTPUT_DIR=out MAKEFUN_VERBOSE=1 python3 -P -s main.py
```

Expected output of the last command:

```text
chars=606 sha256=5c9655af387452e825ace9fec8ed9db677d0fdb6ff10ae90f919d54c381ee824
```

2. **Exact bytes, characters, SHA-256, no trailing newline, and gate negative tests (`SystemExit`):**

> Note: `python3 -P -s` deliberately excludes the current working directory from `sys.path`, so the test script loads `main.py` via `importlib.util.spec_from_file_location`.

```sh
python3 -P -s - <<'PY'
import hashlib
import importlib.util
from pathlib import Path

EXPECTED_SHA256 = "5c9655af387452e825ace9fec8ed9db677d0fdb6ff10ae90f919d54c381ee824"

raw = Path("out/entry.txt").read_bytes()
text = raw.decode("utf-8")

assert len(raw) == 606, f"Expected 606 bytes, got {len(raw)}"
assert len(text) == 606, f"Expected 606 chars, got {len(text)}"
assert 1 <= len(text) <= 800
assert text.strip(), "Entry must not be whitespace-only"
assert not text.endswith("\n"), "Entry must not end with a trailing newline"
digest = hashlib.sha256(raw).hexdigest()
assert digest == EXPECTED_SHA256, f"SHA-256 mismatch: {digest}"

# Verify gram math and all 7 public notes
assert 5 + 2 + 6 + 3 + 8 + 9 + 2 == 35
assert 35 + 315 == 350
for note in ("lemon", "grapefruit", "mint", "ginger", "cedarwood", "sandalwood", "incense"):
    assert note in text, f"Missing public note: {note}"

# Load main.py under -P -s and test gate rejections
spec = importlib.util.spec_from_file_location("main", "main.py")
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

assert mod.CHAR_LIMITS == (1, 800)
assert mod.build_entry() == text

for label, bad_input in [
    ("empty", ""),
    ("whitespace-only", "   \n\t  "),
    ("over-800", "a" * 801),
]:
    try:
        mod.build_entry(bad_input)
    except SystemExit:
        pass
    else:
        raise AssertionError(f"Gate failed to reject {label} input with SystemExit")

# Also test dynamic fallback when RECIPE_TEXT is monkeypatched
orig = mod.RECIPE_TEXT
try:
    for label, bad_input in [("patched-empty", ""), ("patched-over-800", "b" * 801)]:
        mod.RECIPE_TEXT = bad_input
        try:
            mod.build_entry()
        except SystemExit:
            pass
        else:
            raise AssertionError(f"Gate failed to reject {label} via RECIPE_TEXT with SystemExit")
finally:
    mod.RECIPE_TEXT = orig

print("ALL CHECKS PASSED:", len(raw), "bytes,", len(text), "chars, sha256:", digest)
PY
```

Expected output:

```text
ALL CHECKS PASSED: 606 bytes, 606 chars, sha256: 5c9655af387452e825ace9fec8ed9db677d0fdb6ff10ae90f919d54c381ee824
```

3. **README badge & placeholder check:**

```sh
grep -F "https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d.svg" README.md
grep -F "https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d/myvivlos/bleu-kitchen-perfume/rank.svg" README.md
grep -F "https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d/myvivlos/bleu-kitchen-perfume/reward.svg" README.md
! grep -E '\{owner\}|\{repo\}|\{description\}|\{run\}|\{referral_code\}|img\.shields\.io' README.md
```

All four commands must exit `0`.

4. **Protected files and repository cleanliness check:**

```sh
git diff 3d116c1 -- LICENSE RULES.txt .makefun/owner.json .gitignore
ls -A
```

Expected: empty diff; repository root contains only `.git`, `.gitignore`, `.makefun`, `LICENSE`, `README.md`, `RULES.txt`, `main.py`, `plan.md`, and gitignored `out` (optional).

---

## 5. Risks and Fallback

### Hard Invariants (NEVER Violate)

1. **Fixed recipe text (byte-for-byte):** `RECIPE_TEXT` MUST be copied verbatim without rewriting, rewording, reformatting, trimming, or extending it. The exact 9 lines (606 UTF-8 bytes, no trailing newline) are:

```text
Bleu-Inspired Kitchen Perfume (350 g total, 10%)
Top: lemon oil 5 g, mint oil 2 g
Heart: grapefruit oil 6 g, ginger oil 3 g
Base: cedarwood oil 8 g, sandalwood oil 9 g, incense oil 2 g
1. Weigh all seven oils into a clean 100 ml glass bottle.
2. Add 315 g of 95% ethanol, cap, and swirl gently for 1 minute.
3. Macerate 3 weeks in a cool, dark cupboard, swirling 20 seconds every 3 days.
4. Filter through a coffee filter into a labelled spray bottle; store upright, away from heat and light.
Patch test: mix 1 drop with 1 ml carrier oil, dab a little on your inner arm, and wait 24 hours before wider use.
```

2. **Exact gram arithmetic:**
   - Top: `5 g` lemon + `2 g` mint = `7 g`
   - Heart: `6 g` grapefruit + `3 g` ginger = `9 g`
   - Base: `8 g` cedarwood + `9 g` sandalwood + `2 g` incense = `19 g`
   - Total essential oils: `5 + 2 + 6 + 3 + 8 + 9 + 2 = 35 g`
   - Carrier alcohol: `315 g` of 95% ethanol
   - Total batch weight: `35 g + 315 g = 350 g` (`35 / 350 = 10%` concentration)

3. **Fallback rule:** If any verification check fails (wrong byte count, wrong char count, SHA-256 mismatch, trailing newline, encoding error, gate test failure, or `-P -s` failure), **fix `main.py` — NEVER modify the recipe text.**

### Specific Failure Modes & Mitigations

| Risk | How It Happens | Mitigation / Fallback |
| --- | --- | --- |
| Byte count is `607` instead of `606` | Trailing `\n` introduced by a triple-quoted string, `echo`, or `print()` into the file | Use the parenthesized string literal in Step 3 and `output_path.write_bytes(entry.encode("utf-8"))`; verify `not text.endswith("\n")`. |
| SHA-256 mismatch | Typo, smart quote, missing space, or CRLF line ending in `RECIPE_TEXT` | Diff `out/entry.txt` line-by-line against Section 5's exact text block and fix the literal in `main.py`. |
| `ModuleNotFoundError` in grader | Importing a local helper module or third-party package under `python3 -P -s` | Keep `main.py` 100% single-file Python 3 stdlib (`hashlib`, `os`, `pathlib`). |
| `repo_readme` intake rejection | Typo in slug/owner/repo badge URLs, badges placed inside a code fence, or leftover `{owner}` placeholder | Copy Section 3 Step 4 `README.md` verbatim and run Section 4.2 check #3. |
| `thinking_revised` transcript rejection | Writing `main.py` once in full and never revising it (`min_file_writes 2`) | Follow Steps 2 and 3 across two separate assistant turns so two assistant messages contribute to final `main.py`. |
| Accidentally committing `out/` or editing protected files | Running `git add .` or editing `LICENSE`/`RULES.txt`/`.makefun/owner.json`/`.gitignore` | Always use explicit `git add plan.md` (Commit 1) and `git add main.py README.md` (Commit 2), and verify `git diff 3d116c1 -- LICENSE RULES.txt .makefun/owner.json .gitignore` is empty. |
