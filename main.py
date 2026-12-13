import os
from pathlib import Path

LINE = (
    "Hello world takes one line; my 400-line config is the other 399 "
    "explaining why I can't be trusted with one."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
