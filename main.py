import os

# Revised: cut every wasted word (155 -> tighter) so it reads
# like a real text. "again" carries the daily ritual, 3:00 PM / 9 /
# noon carry the betrayal in numbers, and the last line is the
# identity verdict: the mug is the only coworker who works.
TEXT = (
    "Intervention again, Dave. It's 3:00 PM: I made you human at 9, "
    "sat empty since noon. Refill me. I'm your only coworker who works."
)


def main():
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
