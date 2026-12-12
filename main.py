import os
from pathlib import Path


ENTRY = (
    "ERR_BEDTIME_BLOCKED: Shutdown suspended until a six-year-old receives "
    "a glass of water and proof of an afterlife."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
