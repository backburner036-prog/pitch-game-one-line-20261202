"""Pitch a Game in One Line — make.fun bounty u-shino-pitch-a-game-in-one-line-a0014c57.

Deterministic program: writes a single one-line game pitch (110 chars)
to /output/entry.txt, with no trailing newline.

The pitch (chosen in ANALISA.md after screening 12 candidates against the
judge's weighted criteria) names the game BLINK, states its hook — the world
only moves when you blink — and pictures one concrete playable moment: every
boss fight is a staring contest you can't afford to lose.
"""

TEXT = "BLINK: the world only moves when you blink, so every boss fight is a staring contest you can't afford to lose."


def check_len(text: str) -> int:
    """Return the character count, asserting the 1..140 gate.

    Also rejects whitespace-only text and any newline inside the entry,
    so the output is guaranteed to be exactly one non-blank line.
    """
    assert text.strip(), "entry must not be whitespace-only"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    n = len(text)
    assert 1 <= n <= 140, f"entry must be 1-140 chars, got {n}"
    return n


def main() -> None:
    n = check_len(TEXT)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    # Round-trip verification: read back and compare exactly.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        back = f.read()
    assert back == TEXT, "round-trip mismatch"
    print(f"OK: wrote {n} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
