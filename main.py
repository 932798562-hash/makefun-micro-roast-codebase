# One Line, No Mercy: Roast Your Codebase - make.fun entry
# Program/v1 harness: this program writes the entry line to /output/entry.txt.
import os

LINE = (
    "Our codebase has 4,000 lines of 'temporary' workarounds older than "
    "the intern, and the only documented function is the one that pages "
    "me at 2am."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)

    for p in ("/output/entry.txt", "entry.txt"):
        if os.path.exists(p):
            os.chmod(p, 0o644)
if __name__ == "__main__":
    main()
