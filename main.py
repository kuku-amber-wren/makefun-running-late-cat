"""Entry for One Line: The Funniest Reason You Are Running Late Today.

Revised draft: gave the cat a second beat — it judged the backup
shirt too — and framed surrendering as respecting a review process,
which makes the excuse land without any setup.
Gate: one line, at most 200 characters. Writes /output/entry.txt.
"""

import os

MAX_CHARS = 200
ENTRY = (
    "Sorry I'm late — my cat sat on my clean shirt, looked offended "
    "by the backup, and I respected the review process."
)


def build_entry() -> str:
    """Assemble the excuse: the cat, the backup shirt, the surrender."""
    opening = "Sorry I'm late — my cat sat on my clean shirt,"
    middle = "looked offended by the backup,"
    ending = "and I respected the review process."
    return f"{opening} {middle} {ending}"


def check_entry(entry: str) -> None:
    """Enforce the gate and keep the cat's verdict in the line."""
    assert "\n" not in entry, "entry must be one line"
    assert 0 < len(entry) <= MAX_CHARS, f"entry is {len(entry)} characters"
    assert entry.strip(), "entry must not be blank"
    assert "review process" in entry, "the punchline must stay"


def main() -> None:
    entry = build_entry().strip()
    check_entry(entry)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)
    print(f"OK: {len(entry)} chars: {entry}")


if __name__ == "__main__":
    main()
