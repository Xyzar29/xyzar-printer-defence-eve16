import os
from pathlib import Path

LINE = (
    "You sent 38 pages five minutes before the deadline, one corner "
    "already bent; I printed 37, jammed on the last: 97% is still "
    "this office's best score."
)


def main() -> None:
    if not 1 <= len(LINE) <= 200:
        raise ValueError("entry line must be 1 to 200 characters")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
