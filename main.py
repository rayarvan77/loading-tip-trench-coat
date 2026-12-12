"""A loading-screen tip for the long level called adulthood.

One sentence, second person, fake-helpful on the surface and
quietly true underneath: feed the player before the boss fight.
"""

from pathlib import Path

# The whole entry. A single sentence, well under twenty-five words.
TIP = (
    "Tip: When energy is low, eat first — most adult debuffs "
    "are just hunger in a trench coat."
)

MAX_CHARS = 160
MAX_WORDS = 25


def render() -> str:
    """Return the tip exactly as the judge should read it."""
    return TIP.strip()


def check(line: str) -> None:
    """Refuse to ship anything the gate or the brief would reject."""
    assert line, "the loading screen stayed blank"
    assert "\n" not in line, "one sentence, on one line"
    assert len(line) <= MAX_CHARS, f"{len(line)} chars over the gate"
    assert len(line.split()) <= MAX_WORDS, "over the word budget"
    assert line.startswith("Tip:"), "loading screens announce themselves"
    assert line.endswith("."), "the tip should close cleanly"


def main() -> None:
    line = render()
    check(line)
    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(line + "\n", encoding="utf-8")
    except OSError:
        # Local run outside the harness: keep the tip beside the script.
        Path("entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
