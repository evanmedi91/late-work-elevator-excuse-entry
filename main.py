"""The Elevator Accepted -- writes the entry text to /output/entry.txt."""
import os

TEXT = 'I left on time; my calendar invited me to a meeting in the elevator, and the elevator accepted on my behalf.'
LIMIT = 140


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    assert 1 <= len(TEXT) <= LIMIT and TEXT.strip() and "\n" not in TEXT
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
