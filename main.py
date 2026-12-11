import os

TEXT = (
    "Restart required to install updates. 'Remind me later' was "
    "clicked 47 times, so at 3:12 a.m. we restart anyway, close your "
    "40 unsaved tabs, and reopen only Edge, to ask if it's your default yet."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    os.chmod(path, 0o644)
    print(TEXT)


if __name__ == "__main__":
    main()
