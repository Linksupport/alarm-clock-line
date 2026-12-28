import os
import sys

TEXT = "Tomorrow-me said I could have these minutes, and tomorrow-me has never let me down before."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    sys.exit(main())
