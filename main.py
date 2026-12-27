"""Write one funny fridge complaint line to the entry output file."""

from pathlib import Path

ENTRY = (
    "You stand in my light claiming there's nothing to eat, surrounded by "
    "three cheeses, Tuesday's leftovers, and condiments older than your last hobby."
)


def self_check(entry: str) -> None:
    """Validate the entry against the one line bounty constraints."""
    assert "\n" not in entry, "entry must be exactly one line"
    assert entry.strip() == entry, "entry must not have surrounding whitespace"
    assert len(entry) + 1 <= 280, "entry plus newline must fit in 280 characters"
    assert entry.endswith("."), "entry must end with punctuation"
    assert "  " not in entry, "entry must not contain double spaces"
    assert 120 <= len(entry) <= 170, "entry should stay in the punchy target band"
    assert entry.startswith("You stand in my light"), "fridge must speak in first person"
    beats = ["my light", "nothing to eat", "cheeses", "leftovers", "condiments", "hobby"]
    for beat in beats:
        assert beat in entry, f"missing joke beat: {beat}"


def main() -> None:
    self_check(ENTRY)
    try:
        output = Path("/output/entry.txt")
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        Path("./entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
