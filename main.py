"""Write the entry text for the make.fun bounty.

The judge brief asks for an App Store description, so the entry is a
store listing for an app that helps when you are running late to work:
it drafts the excuse, alerts your boss, and shares your ETA.
"""

import os

ENTRY = (
    "Running late? LateAgain writes the excuse, alerts your boss and "
    "shares your live ETA before you find your shoes. Pick how late "
    "you are and it drafts a fresh, funny, believable message matched "
    "to your commute, weather and first meeting, from \"the train "
    "adopted a goat\" to an honest delay, never repeated.\n"
    "- One-tap excuses in your own voice\n"
    "- Live ETA and delay alerts for your team\n"
    "- Alarms that learn your real commute\n"
    "Download LateAgain and be late like a professional."
)


def validate(text: str) -> None:
    # The gate accepts UTF-8 text of 1 to 500 characters, not only
    # whitespace; fail loudly here rather than ship an invalid entry.
    if not text.strip():
        raise ValueError("entry must not be blank")
    if len(text) > 500:
        raise ValueError(f"entry is {len(text)} characters, over the 500 limit")
    # Round-trip through UTF-8 so an unencodable character fails here,
    # not at the gate.
    text.encode("utf-8").decode("utf-8")


def main() -> None:
    validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
