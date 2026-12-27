"""One Polite Rule for the Office Microwave.

Angles drafted:
1. Please cover your food, wipe your splashes, and know that reheating fish will be received as a polite declaration of war.
2. With love: lid on, splatters wiped — and whoever's curry exploded in here, we forgive you, the moment you clean it.
3. Kindly leave the microwave as you found it, minus the smell of your lunch.

Winner: Angle 2. It is an actual usable sign — two clear rules — and the curry forgiveness is the joke with a condition attached.
"""

import os
from pathlib import Path

ENTRY = "With love: lid on, splatters wiped — and whoever's curry exploded in here, we forgive you, the moment you clean it."


def main() -> None:
    assert 1 <= len(ENTRY) <= 180, "entry must be 1 to 180 characters"
    assert ENTRY.strip(), "entry must not be only white space"
    assert "curry" in ENTRY and "clean it" in ENTRY, "rule must keep the curry and the forgiveness"
    assert "\n" not in ENTRY, "entry must be one line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"characters: {len(ENTRY)}")


if __name__ == "__main__":
    main()

# Final note: forgiveness is instant, but only once the curry explosion
# has been cleaned up by whoever caused it.
