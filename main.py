"""Entry program for the make.fun Kitchen Perfumery Bleu-inspired perfume bounty.

Writes a validated UTF-8 DIY perfume recipe (no trailing newline) to
``<MAKEFUN_OUTPUT_DIR>/entry.txt`` (defaulting to ``/output/entry.txt``).
"""

import hashlib
import os
from pathlib import Path

CHAR_LIMITS: tuple[int, int] = (1, 800)
OUTPUT_FILENAME: str = "entry.txt"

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
    output_path = target_dir / OUTPUT_FILENAME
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
