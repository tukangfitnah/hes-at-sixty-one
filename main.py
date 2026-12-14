"""A dying battery delivers its verdict on Sunday dinner."""

# The 61% detail lands last on purpose: it is the punchline timing.
import os

# The whole scene in one breath: a weekly family dinner spent
# hiding behind a phone, and a father doing exactly the same
# thing back -- only his battery is winning.
VERDICT = (
    "3%: you spent Sunday dinner avoiding your dad through me; "
    "he's avoiding you on his, at 61%."
)


def output_path():
    """Prefer the harness output directory, fall back to a local one."""
    try:
        os.makedirs("/output", exist_ok=True)
        return "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        return os.path.join("output", "entry.txt")


def main():
    with open(output_path(), "w", encoding="utf-8") as handle:
        handle.write(VERDICT + "\n")


if __name__ == "__main__":
    main()
