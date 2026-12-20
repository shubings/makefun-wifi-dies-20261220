"""One funny sentence: the backup plan when Wi-Fi dies (max 240 chars).

Construction: an escalating restart sequence (router, laptop, entire
personality) builds rhythm, then the sentence swerves outdoors to a
Victorian-child image -- the absurd final step sells how helpless a
disconnected modern person feels. No links, names, or personal details.
"""

import os

ENTRY = (
    "When the Wi-Fi dies, I restart the router, then my laptop, then my "
    "entire personality, and finally go outside to stare at the sky like "
    "a Victorian child discovering weather for the first time."
)
LIMIT = 240  # one-sentence cap, asserted before writing


def main() -> None:
    assert 1 <= len(ENTRY) <= LIMIT, f"entry is {len(ENTRY)} chars, limit {LIMIT}"
    assert "\n" not in ENTRY, "entry must be one line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    elif os.path.isdir("/output") and os.access("/output", os.W_OK):
        out_dir = "/output"
    else:
        out_dir = "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
