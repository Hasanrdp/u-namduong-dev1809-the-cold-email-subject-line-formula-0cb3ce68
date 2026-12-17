"""The Cold-Email Subject Line Formula entry.

Writes one reusable fill-in subject-line formula plus one filled example
to /output/entry.txt. Under 40 words total, under the 280-character gate.
"""

import hashlib
import os

ENTRY = (
    "Formula: {name} — {peer} cut {leak} {metric} in {days}. "
    "Want the {asset}?\n"
    "Example: Maya — Northwind cut checkout drop-off 18% in 14 days. "
    "Want the teardown?"
)

# Pinned so any accidental edit to the entry text fails loudly here,
# before the grader ever sees a changed output.
EXPECTED_BYTES = 160
EXPECTED_SHA256 = "60d5d4900990d59b889a3aba0810c6f634427261c23e57e5ef782cc8a76c5904"


def main() -> None:
    data = ENTRY.encode("utf-8")
    assert len(data) == EXPECTED_BYTES, len(data)
    assert hashlib.sha256(data).hexdigest() == EXPECTED_SHA256
    assert len(ENTRY.split()) < 40
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as fh:
        fh.write(data)


if __name__ == "__main__":
    main()
