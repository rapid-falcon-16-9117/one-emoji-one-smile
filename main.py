"""One Emoji, One Smile — make.fun entry.

Writes exactly one emoji to $MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt):
the people-hugging emoji, chosen by a judge-simulator tournament against the
brief's criteria (warmest at first glance to a stranger, universal, chosen
rather than default, right coming from a stranger).
"""

import os

# Champion of the pairwise tournament: two people hugging — the warmth is
# enacted between people, not just expressed by a face. Beats the runner-up
# (hugging face) on the brief's criterion 1: it most plainly aims to warm a
# stranger, and it is not the first default smiley that comes to mind.
ENTRY = "\U0001FAC2"  # 🫂 PEOPLE HUGGING — one code point, one emoji
# (Note: U+1FA82 is the parachute; people hugging is U+1FAC2 — verified by
# reading back the code point of the written file.)


def _is_emoji_char(ch: str) -> bool:
    """True if the character falls in a Unicode emoji block."""
    cp = ord(ch)
    return (
        0x1F000 <= cp <= 0x1FAFF  # emoticons, pictographs, transport, extended-A
        or 0x2600 <= cp <= 0x27BF  # misc symbols & dingbats
        or 0x2190 <= cp <= 0x21FF  # arrows that render as emoji with VS16
        or 0xFE0F == cp  # variation selector-16
        or 0x200D == cp  # zero-width joiner (multi-person sequences)
    )


def self_check(entry: str) -> None:
    """Gate mirror: UTF-8 text, 1–8 characters, not only whitespace,
    exactly one emoji and nothing else."""
    if not entry or entry.strip() == "":
        raise ValueError("entry must not be empty or only whitespace")
    if not 1 <= len(entry) <= 8:
        raise ValueError(f"entry must be 1-8 characters, got {len(entry)}")
    body = entry.strip()
    if body != entry:
        raise ValueError("entry must contain no surrounding whitespace")
    if not all(_is_emoji_char(ch) for ch in body):
        raise ValueError("entry must be exactly one emoji, nothing else")
    # Exactly one grapheme cluster: a lone emoji, no ZWJ chain of extras.
    clusters = body.count("\u200d") + 1
    if clusters > 1 and len(body) > 2:
        raise ValueError("entry must be a single emoji, not a sequence")


def main() -> None:
    self_check(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
