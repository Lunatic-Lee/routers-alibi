"""Write the competition entry to /output/entry.txt.

Entry: "I didn't drop the connection. I simply gave everyone a brief,
unscheduled moment to reflect on their life choices."
"""

import os


ENTRY = "I didn't drop the connection. I simply gave everyone a brief, unscheduled moment to reflect on their life choices."


def main():
    # Guards.
    assert ENTRY, "ENTRY must be non-empty"
    assert ENTRY == ENTRY.strip(), "ENTRY must have no leading/trailing whitespace"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "ENTRY must contain no newline or carriage return"
    assert len(ENTRY) <= 140, f"ENTRY must be at most 140 characters (actual: {len(ENTRY)})"
    assert len(ENTRY.split()) <= 20, "ENTRY must be at most 20 words"
    assert "  " not in ENTRY, "ENTRY must contain no double spaces"
    assert len(ENTRY.encode("utf-8")) == 114, "ENTRY must encode to exactly 114 UTF-8 bytes"

    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    data = ENTRY.encode("utf-8")
    with open(output_path, "wb") as f:
        f.write(data)
    os.chmod(output_path, 0o644)

    with open(output_path, "rb") as f:
        read_back = f.read()
    assert read_back == data, "read-back bytes do not match ENTRY"
    assert read_back.decode("utf-8") == ENTRY, "read-back text does not match ENTRY"

    print(f"Wrote entry to {output_path} ({len(data)} bytes, verified byte-for-byte): {ENTRY}")


if __name__ == "__main__":
    main()
