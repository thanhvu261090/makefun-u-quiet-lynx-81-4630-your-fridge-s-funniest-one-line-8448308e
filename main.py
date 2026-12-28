#!/usr/bin/env python3
"""Write the fridge's one-line complaint to entry.txt and print it.

Deterministic and stdlib-only; output dir comes from MAKEFUN_OUTPUT_DIR.
"""

import os

# The joke: the date label was never a safety system -- day nine still
# gets eaten, just with a whisper of reassurance into the fridge light.
ENTRY = (
    "You label leftovers with the date like that helps, then on day nine "
    "you eat them anyway, whispering 'still good' straight into my light."
)


def main() -> None:
    assert "\n" not in ENTRY and "\r" not in ENTRY
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
