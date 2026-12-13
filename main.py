"""Write the 400-line config excuse one-liner to /output/entry.txt."""
import os

# The excuse is built from short pieces so the file stays easy to read.
PARTS = [
    "I gave hello world a 400-line config",
    "so it could fail gracefully, retry politely,",
    "and log the outage in triplicate \u2014",
    "one line says hello, the other 399",
    "make sure nobody can prove it didn\u2019t.",
]

ENTRY_TEXT = " ".join(PARTS)


def write_entry():
    destination = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(destination, exist_ok=True)
    target = os.path.join(destination, "entry.txt")
    assert 1 <= len(ENTRY_TEXT) <= 300, "entry must be 1 to 300 characters"
    with open(target, "w", encoding="utf-8") as stream:
        stream.write(ENTRY_TEXT)


if __name__ == "__main__":
    write_entry()
