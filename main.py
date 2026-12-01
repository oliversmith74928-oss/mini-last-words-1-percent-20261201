"""Last Words at 1 Percent — a text Mini entry.

Writes one line of last words from a phone at 1% battery to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Python standard library only. Deterministic: the same line every run.
"""

import os

ENTRY = (
    "Deleting all 4,000 photos of your ex before the cloud backs them up. "
    "Goodbye \u2014 tell the charger I died a hero."
)

# The line, by design:
#   Setup   — the phone spends its last percent doing one useful, specific
#             phone job (deleting the ex's photos before the cloud grabs them).
#   Punchline — a hero's farewell addressed to the charger, the one thing
#             that arrived too late. Fresh angle: no begging for more time,
#             no promise to be good next time — just a phone going out on
#             its own terms.
#   Budget  — well under the 200-character gate, single line, no padding.


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
