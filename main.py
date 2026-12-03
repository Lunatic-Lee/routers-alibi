"""Write the competition entry line for The Router's Alibi.

This script produces exactly one file, ``/output/entry.txt``, holding the
fixed entry sentence with no trailing newline. After writing, it reads the
file back and compares the bytes against the expected value, so a bad write
fails loudly instead of shipping silently.
"""

import os

ENTRY = "I didn't drop the connection. I simply gave everyone a brief, unscheduled moment to reflect on their life choices."

OUTPUT_PATH = "/output/entry.txt"
EXPECTED_BYTES = 114


def main():
    """Write the entry, then verify it byte-for-byte."""
    payload = ENTRY.encode("utf-8")

    # The entry must be a single line with no surrounding whitespace.
    assert ENTRY, "entry string must not be empty"
    assert ENTRY == ENTRY.strip(), "entry has leading or trailing whitespace"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert len(ENTRY) <= 140, "entry is over the 140-character limit"
    assert len(payload) == EXPECTED_BYTES, (
        f"entry is {len(payload)} UTF-8 bytes, expected exactly "
        f"{EXPECTED_BYTES} bytes for the submitted sentence"
    )

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(payload)

    # Read back and confirm what actually landed on disk matches exactly.
    with open(OUTPUT_PATH, "rb") as handle:
        written = handle.read()
    assert written == payload, "file on disk does not match the entry bytes"

    os.chmod(OUTPUT_PATH, 0o644)
    print(f"OK: wrote {len(written)} bytes to {OUTPUT_PATH}")
    print(written.decode("utf-8"))


if __name__ == "__main__":
    main()
