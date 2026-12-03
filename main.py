import os
import sys

LINE = "Fixed: the snooze button now adds nine minutes, which do not exist on any clock."

if not 1 <= len(LINE) <= 180 or "\n" in LINE:
    raise SystemExit("entry line breaks the one-line, 1-180 character gate")


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
