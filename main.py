"""Call SOL/USD at $57.80 tomorrow as $60 gives way again."""

from os import environ
from pathlib import Path


ENTRY = (
    "SOL/USD hits $57.80 tomorrow as $60 gives way again, forcing exchanges "
    "to market-sell leveraged long positions."
)


def main() -> None:
    output_dir = Path(environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
