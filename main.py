import os
from pathlib import Path


def main():
    # Resolve the entry text relative to this file, not the cwd.
    here = Path(__file__).resolve().parent
    line = (here / "line.txt").read_text(encoding="utf-8").strip()
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        out = Path(output_dir)
        out.mkdir(parents=True, exist_ok=True)
        (out / "entry.txt").write_text(line, encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
